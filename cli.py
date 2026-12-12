"""Command-line interface."""
import argparse
import sys

from . import __version__, core, storage


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="taskmate", description="A tiny to-do manager.")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command", required=True)

    a = sub.add_parser("add", help="add a task")
    a.add_argument("title")
    a.add_argument("-p", "--priority", choices=core.PRIORITIES, default="medium")

    l = sub.add_parser("list", help="list tasks")
    l.add_argument("-a", "--all", action="store_true", help="include completed tasks")

    d = sub.add_parser("done", help="mark a task as done")
    d.add_argument("id", type=int)

    r = sub.add_parser("remove", help="delete a task")
    r.add_argument("id", type=int)
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    tasks = storage.load()
    try:
        if args.command == "add":
            t = core.add_task(tasks, args.title, args.priority)
            print(f"Added #{t['id']}: {t['title']} [{t['priority']}]")
        elif args.command == "list":
            shown = core.filter_tasks(tasks, args.all)
            if not shown:
                print("Nothing to do. Nice!")
            for t in shown:
                mark = "x" if t["done"] else " "
                print(f"[{mark}] #{t['id']:<3} {t['title']}  ({t['priority']})")
        elif args.command == "done":
            t = core.complete_task(tasks, args.id)
            print(f"Completed #{t['id']}: {t['title']}")
        elif args.command == "remove":
            t = core.remove_task(tasks, args.id)
            print(f"Removed #{t['id']}: {t['title']}")
    except (ValueError, KeyError) as e:
        print(f"Error: {e.args[0]}", file=sys.stderr)
        return 1
    storage.save(tasks)
    return 0


if __name__ == "__main__":
    sys.exit(main())
