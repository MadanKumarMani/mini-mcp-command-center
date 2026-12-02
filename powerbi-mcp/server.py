
import csv
from pathlib import Path
from datetime import datetime, timezone

from mcp.server.fastmcp import FastMCP

# Initialize MCP server
mcp = FastMCP("Power BI Reporting MCP")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CSV_FILE = PROJECT_ROOT / "data" / "tasks.csv"


def load_tasks():
    """Read task records from the shared CSV file."""

    if not CSV_FILE.exists():
        raise FileNotFoundError(f"Task data not found: {CSV_FILE}")

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def normalize_status(status):
    return status.strip().lower().replace("_", " ").replace("-", " ")


def is_overdue(task):
    """A task is overdue if its due date has passed and it is not completed."""

    due_date = task.get("due_date", "").strip()

    if not due_date:
        return False

    try:
        due = datetime.fromisoformat(due_date.replace("Z", "+00:00"))

        if due.tzinfo is None:
            due = due.replace(tzinfo=timezone.utc)

        return (
            due < datetime.now(timezone.utc)
            and normalize_status(task.get("status", "")) != "completed"
        )

    except ValueError:
        return False


@mcp.tool()
def get_task_summary() -> dict:
    """Return total, pending, in-progress, completed and overdue task KPIs."""

    tasks = load_tasks()

    pending = 0
    in_progress = 0
    completed = 0

    for task in tasks:
        status = normalize_status(task.get("status", ""))

        if status == "pending":
            pending += 1
        elif status == "in progress":
            in_progress += 1
        elif status == "completed":
            completed += 1

    return {
        "total_tasks": len(tasks),
        "pending_tasks": pending,
        "in_progress_tasks": in_progress,
        "completed_tasks": completed,
        "overdue_tasks": sum(is_overdue(t) for t in tasks)
    }


@mcp.tool()
def get_overdue_tasks() -> list:
    """Return tasks whose due dates have passed and are not completed."""

    tasks = load_tasks()

    return [
        {
            "task_id": task.get("task_id"),
            "task_name": task.get("task_name"),
            "status": task.get("status"),
            "due_date": task.get("due_date")
        }
        for task in tasks
        if is_overdue(task)
    ]


@mcp.tool()
def get_completion_rate() -> dict:
    """Calculate the percentage of completed tasks."""

    tasks = load_tasks()
    total = len(tasks)

    completed = sum(
        1 for task in tasks
        if normalize_status(task.get("status", "")) == "completed"
    )

    percentage = round((completed / total) * 100, 2) if total else 0

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "completion_percentage": percentage
    }


if __name__ == "__main__":
    mcp.settings.host = "127.0.0.1"
    mcp.settings.port = 8001
    mcp.run(transport="streamable-http")
    