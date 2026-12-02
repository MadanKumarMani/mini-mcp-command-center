
import os
import requests
from pathlib import Path
from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP

# Load credentials from the main project .env file
PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("TRELLO_API_KEY")
API_TOKEN = os.getenv("TRELLO_TOKEN")

BOARD_ID = "6b0e5770b02bfd07d8a81703"

LISTS = {
    "pending": "6b0e5770b02bfd07d8a81732",
    "in progress": "6b0e5770b02bfd07d8a81733",
    "completed": "6b0e5770b02bfd07d8a81734"
}

BASE_URL = "https://api.trello.com/1"

mcp = FastMCP("Trello MCP Server")


def trello_request(method, endpoint, **kwargs):
    """Send authenticated requests to Trello."""
    if not API_KEY or not API_TOKEN:
        raise ValueError("Trello credentials are missing from .env")

    params = kwargs.pop("params", {})
    params.update({
        "key": API_KEY,
        "token": API_TOKEN
    })

    response = requests.request(
        method,
        f"{BASE_URL}/{endpoint}",
        params=params,
        timeout=30,
        **kwargs
    )

    response.raise_for_status()
    return response.json() if response.content else {}



@mcp.tool()
def create_task(name: str, description: str = "",
                status: str = "pending") -> dict:
    """Create a Trello task while checking for duplicate task names."""

    name = " ".join(name.strip().split())

    if not name:
        return {"error": "Task name cannot be empty"}

    list_id = LISTS.get(status.lower())

    if not list_id:
        return {
            "error": "Status must be pending, in progress, or completed"
        }

    # Fetch existing cards from the Trello board
    existing_cards = trello_request(
        "GET",
        f"boards/{BOARD_ID}/cards"
    )

    # Check for an existing task with the same name
    for existing in existing_cards:
        if " ".join(existing["name"].strip().split()).casefold() == name.casefold():
            return {
                "success": False,
                "duplicate": True,
                "message": "A task with this name already exists.",
                "task": existing["name"],
                "card_id": existing["id"],
                "url": existing["url"]
            }

    # Create a new card only if no duplicate exists
    card = trello_request(
        "POST",
        "cards",
        params={
            "idList": list_id,
            "name": name,
            "desc": description
        }
    )

    return {
        "success": True,
        "duplicate": False,
        "task": card["name"],
        "card_id": card["id"],
        "url": card["url"],
        "status": status.lower()
    }



@mcp.tool()
def list_tasks(status: str = "all") -> list:
    """List Trello tasks, optionally filtered by status."""
    status = status.lower()

    if status == "all":
        lists = LISTS
    elif status in LISTS:
        lists = {status: LISTS[status]}
    else:
        return [{"error": "Invalid status"}]

    tasks = []

    for list_name, list_id in lists.items():
        cards = trello_request(
            "GET",
            f"lists/{list_id}/cards"
        )

        for card in cards:
            tasks.append({
                "name": card["name"],
                "card_id": card["id"],
                "status": list_name,
                "url": card["url"],
                "due": card.get("due")
            })

    return tasks


@mcp.tool()
def assign_task(card_id: str, member_id: str) -> dict:
    """Assign a Trello card to a board member."""
    result = trello_request(
        "POST",
        f"cards/{card_id}/idMembers",
        params={"value": member_id}
    )

    return {
        "success": True,
        "card_id": card_id,
        "result": result
    }


@mcp.tool()
def update_task_status(card_id: str, status: str) -> dict:
    """Move a Trello card to a different status list."""
    list_id = LISTS.get(status.lower())

    if not list_id:
        return {"error": "Status must be pending, in progress, or completed"}

    card = trello_request(
        "PUT",
        f"cards/{card_id}",
        params={"idList": list_id}
    )

    return {
        "success": True,
        "task": card["name"],
        "card_id": card["id"],
        "new_status": status,
        "url": card["url"]
    }


if __name__ == "__main__":
    mcp.run(transport="streamable-http")
