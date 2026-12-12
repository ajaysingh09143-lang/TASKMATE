"""Load and save tasks as JSON."""
import json
import os
from pathlib import Path


def default_path() -> Path:
    """Where tasks are stored. Override with the TASKMATE_FILE env variable."""
    env = os.environ.get("TASKMATE_FILE")
    return Path(env) if env else Path.home() / ".taskmate.json"


def load(path: Path | None = None) -> list[dict]:
    path = path or default_path()
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return []


def save(tasks: list[dict], path: Path | None = None) -> None:
    path = path or default_path()
    path.write_text(json.dumps(tasks, indent=2), encoding="utf-8")
