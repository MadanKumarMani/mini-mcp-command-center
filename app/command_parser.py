
import re


def parse_command(message):

    message = message.strip()

    # 1. Create task
    match = re.search(
        r"create a task named (.+?)(?: and assign it to (.+))?$",
        message,
        re.IGNORECASE
    )

    if match:
        return {
            "intent": "create_task",
            "task_name": match.group(1).strip(),
            "assignee": (
                match.group(2).strip()
                if match.group(2) else None
            )
        }

    # 2. List pending tasks
    if re.search(
        r"(show|list|get) all pending tasks",
        message,
        re.IGNORECASE
    ):
        return {
            "intent": "list_tasks",
            "status": "pending"
        }

    # 3. Assign task
    match = re.search(
        r"assign (.+?) to (.+)",
        message,
        re.IGNORECASE
    )

    if match:
        return {
            "intent": "assign_task",
            "task_name": match.group(1).strip(),
            "assignee": match.group(2).strip()
        }

    # 4. Update task status
    match = re.search(
        r"mark (.+?) (?:as )?(completed|complete|done)",
        message,
        re.IGNORECASE
    )

    if match:
        return {
            "intent": "update_task_status",
            "task_name": match.group(1).strip(),
            "status": "completed"
        }

    # 5. Get performance report
    if re.search(
        r"(show|get) (the )?task performance report",
        message,
        re.IGNORECASE
    ):
        return {
            "intent": "get_task_report"
        }

    # Unknown command
    return {
        "intent": "unknown"
    }
