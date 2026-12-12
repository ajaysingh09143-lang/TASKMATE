"""Task logic, kept free of any I/O so it is easy to test."""
from datetime import datetime

PRIORITIES = ("low", "medium", "high")


def add_task(tasks: list[dict], title: str, priority: str = "medium") -> dict:
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    if priority not in PRIORITIES:
        raise ValueError(f"Priority must be one of: {', '.join(PRIORITIES)}")
    next_id = max((t["id"] for t in tasks), default=0) + 1
    task = {
        "id": next_id,
        "title": title,
        "priority": priority,
        "done": False,
        "created": datetime.now().isoformat(timespec="seconds"),
    }
    tasks.append(task)
    return task


def find_task(tasks: list[dict], task_id: int) -> dict:
    for t in tasks:
        if t["id"] == task_id:
            return t
    raise KeyError(f"No task with id {task_id}.")


def complete_task(tasks: list[dict], task_id: int) -> dict:
    task = find_task(tasks, task_id)
    task["done"] = True
    return task


def remove_task(tasks: list[dict], task_id: int) -> dict:
    task = find_task(tasks, task_id)
    tasks.remove(task)
    return task


def filter_tasks(tasks: list[dict], show_all: bool = False) -> list[dict]:
    rank = {p: i for i, p in enumerate(reversed(PRIORITIES))}
    visible = [t for t in tasks if show_all or not t["done"]]
    return sorted(visible, key=lambda t: (t["done"], rank[t["priority"]], t["id"]))
