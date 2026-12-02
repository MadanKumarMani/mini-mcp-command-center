
import os
import time
import requests
import json
import subprocess
import sys
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GATEWAY_URL = "http://127.0.0.1:4444/rpc"
GATEWAY_TOKEN = os.getenv("MCPGATEWAY_BEARER_TOKEN")

if not BOT_TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN is missing from .env")

if not GATEWAY_TOKEN:
    raise ValueError("MCPGATEWAY_BEARER_TOKEN is missing from .env")

TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}"


def call_mcp_tool(tool_name, arguments=None):
    """Send a tool call through IBM Context Forge."""

    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments or {}
        }
    }

    response = requests.post(
        GATEWAY_URL,
        json=payload,
        headers={
            "Authorization": f"Bearer {GATEWAY_TOKEN}",
            "Content-Type": "application/json"
        },
        timeout=30
    )

    response.raise_for_status()
    return response.json()


def format_mcp_response(response):
    """Convert MCP responses and normal messages into readable text."""

    if isinstance(response, str):
        return response

    if isinstance(response, dict):

        if "message" in response:
            return response["message"]

        if "error" in response and "result" not in response:
            return f"Error: {response['error']}"

        # Handle task creation and status-update responses
        if "success" in response:

            if response.get("success") is True:
                output = (
                    "✅ Task operation successful!\n\n"
                    f"Task: {response.get('task', 'N/A')}\n"
                    f"Status: {response.get('status', 'N/A')}\n"
                    f"Card ID: {response.get('card_id', 'N/A')}\n"
                )

                if response.get("url"):
                    output += f"Trello: {response['url']}\n"

                if response.get("sync_status"):
                    output += f"\n📊 {response['sync_status']}"

                return output

            if response.get("duplicate"):
                return (
                    "⚠️ Duplicate task detected.\n\n"
                    f"Task: {response.get('task', 'N/A')}\n"
                    f"Message: {response.get('message', '')}\n"
                    f"Card ID: {response.get('card_id', 'N/A')}"
                )

            return (
                f"❌ Operation failed: "
                f"{response.get('message', 'Unknown error')}"
            )

    try:
        content = response.get("result", {}).get("content", [])

        if not content:
            return "No data returned."

        all_tasks = []
        result = {}

        for item in content:
            result_text = item.get("text", "")

            try:
                parsed = json.loads(result_text)

                if isinstance(parsed, list):
                    all_tasks.extend(parsed)

                elif isinstance(parsed, dict):
                    if "name" in parsed and "card_id" in parsed:
                        all_tasks.append(parsed)
                    else:
                        result = parsed

            except json.JSONDecodeError:
                continue

        # Format all tasks
        if all_tasks:
            return "📋 TASK LIST\n\n" + "\n\n".join(
                f"Task: {task.get('name', 'N/A')}\n"
                f"Status: {task.get('status', 'N/A')}\n"
                f"Card ID: {task.get('card_id', 'N/A')}"
                for task in all_tasks
            )

        # Format KPI summary
        if "total_tasks" in result:
            return (
                "📊 TASK PERFORMANCE SUMMARY\n\n"
                f"Total Tasks: {result.get('total_tasks', 0)}\n"
                f"Pending: {result.get('pending_tasks', 0)}\n"
                f"In Progress: {result.get('in_progress_tasks', 0)}\n"
                f"Completed: {result.get('completed_tasks', 0)}\n"
                f"Overdue: {result.get('overdue_tasks', 0)}"
            )

        if result:
            return json.dumps(result, indent=2)

        return "No task data returned."

    except Exception:
        return str(response)


def run_data_sync():
    """Automatically synchronize Trello tasks to the CSV file."""

    sync_script = (
        os.path.dirname(os.path.abspath(__file__))
        + "/powerbi-mcp/sync_tasks.py"
    )

    try:
        result = subprocess.run(
            [sys.executable, sync_script],
            capture_output=True,
            text=True,
            timeout=60,
            check=True
        )

        print("Automatic data synchronization completed.")
        print(result.stdout)

        return True

    except subprocess.CalledProcessError as error:
        print("Data synchronization failed:")
        print(error.stderr)
        return False

    except Exception as error:
        print("Synchronization error:", error)
        return False


def process_command(message):
    """Convert Telegram text into an MCP tool call."""

    command = message.strip()
    lower = command.lower()

    if lower == "/list":
        return call_mcp_tool("trello-mcp-list-tasks")

    if lower.startswith("/create "):
        task_name = command[8:].strip()

        if not task_name:
            return {"error": "Please provide a task name."}

        result = call_mcp_tool(
            "trello-mcp-create-task",
            {"name": task_name}
        )

        if result.get("result", {}).get("isError"):
            return result

        content = result.get("result", {}).get("content", [])

        if content:
            try:
                data = json.loads(content[0].get("text", "{}"))

                if data.get("success") is True:
                    if run_data_sync():
                        data["sync_status"] = (
                            "CSV synchronized successfully."
                        )
                    else:
                        data["sync_status"] = (
                            "Task created, but CSV synchronization failed."
                        )

                    return data

                return data

            except (json.JSONDecodeError, AttributeError):
                return result

        return result

    if lower.startswith("/complete "):
        card_id = command[10:].strip()

        result = call_mcp_tool(
            "trello-mcp-update-task-status",
            {"card_id": card_id, "status": "completed"}
        )

        if result.get("result", {}).get("isError"):
            return result

        content = result.get("result", {}).get("content", [])

        if content:
            try:
                data = json.loads(content[0].get("text", "{}"))
                data["status"] = "completed"

                if data.get("success") is True:
                    if run_data_sync():
                        data["sync_status"] = (
                            "CSV synchronized successfully."
                        )
                    else:
                        data["sync_status"] = (
                            "Task updated, but CSV synchronization failed."
                        )

                    return data

                return data

            except (json.JSONDecodeError, AttributeError):
                return result

        return result

    if lower == "/summary":
        return call_mcp_tool("powerbi-mcp-get-task-summary")

    return {
        "message": (
            "Available commands:\n"
            "/list - List tasks\n"
            "/create Task name - Create a task\n"
            "/complete CARD_ID - Complete a task\n"
            "/summary - Get task KPI summary"
        )
    }


def send_message(chat_id, text):
    requests.post(
        f"{TELEGRAM_URL}/sendMessage",
        json={
            "chat_id": chat_id,
            "text": text
        },
        timeout=20
    ).raise_for_status()


def main():
    print("Telegram command bot started.")

    offset = None

    while True:
        try:
            response = requests.get(
                f"{TELEGRAM_URL}/getUpdates",
                params={
                    "offset": offset,
                    "timeout": 25
                },
                timeout=30
            )

            response.raise_for_status()

            for update in response.json().get("result", []):
                offset = update["update_id"] + 1

                message = update.get("message", {})
                chat_id = message.get("chat", {}).get("id")
                text = message.get("text", "")

                if not chat_id or not text:
                    continue

                try:
                    result = process_command(text)
                    output = format_mcp_response(result)

                    send_message(chat_id, output[:4000])

                except Exception as error:
                    print("Command error:", error)

                    send_message(
                        chat_id,
                        "Error processing command. Check the bot logs."
                    )

        except Exception as error:
            print("Polling error:", error)
            time.sleep(5)


if __name__ == "__main__":
    main()
