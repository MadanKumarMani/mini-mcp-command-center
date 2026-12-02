
import os
import csv
import json
import requests
from datetime import datetime, timezone
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
load_dotenv(PROJECT_ROOT / ".env")

GATEWAY_URL = "http://127.0.0.1:4444/rpc"
GATEWAY_TOKEN = os.getenv("MCPGATEWAY_BEARER_TOKEN")

OUTPUT_FILE = PROJECT_ROOT / "data" / "tasks.csv"


def fetch_tasks():
    if not GATEWAY_TOKEN:
        raise ValueError("Gateway token is missing.")

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "trello-mcp-list-tasks",
            "arguments": {}
        }
    }

    response = requests.post(
        GATEWAY_URL,
        headers={
            "Authorization": f"Bearer {GATEWAY_TOKEN}",
            "Content-Type": "application/json"
        },
        json=payload,
        timeout=30
    )

    response.raise_for_status()
    result = response.json()

    if "error" in result:
        raise RuntimeError(result["error"])

    return result["result"]


def extract_tasks(result):
    tasks = []

    for item in result.get("content", []):
        if item.get("type") == "text":
            data = json.loads(item["text"])

            if isinstance(data, dict):
                tasks.append(data)
            elif isinstance(data, list):
                tasks.extend(data)

    return tasks


def sync_tasks():
    result = fetch_tasks()
    tasks = extract_tasks(result)

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    sync_time = datetime.now(timezone.utc).isoformat()

    columns = [
        "task_id",
        "task_name",
        "status",
        "due_date",
        "assigned_member",
        "sync_timestamp"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()

        for task in tasks:
            writer.writerow({
                "task_id": task.get("card_id", ""),
                "task_name": task.get("name", ""),
                "status": task.get("status", ""),
                "due_date": task.get("due", ""),
                "assigned_member": task.get("assigned_member", ""),
                "sync_timestamp": sync_time
            })

    print(f"Tasks synchronized: {len(tasks)}")
    print(f"Sync time (UTC): {sync_time}")
    print(f"CSV saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    sync_tasks()
