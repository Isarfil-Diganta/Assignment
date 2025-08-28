import argparse
from pathlib import Path
import todo_core
def main():
    parser = argparse.ArgumentParser(prog="todo")
    sub = parser.add_subparsers(dest="cmd", required=True)

    # add
    p_add = sub.add_parser("add")
    p_add.add_argument("title")
    p_add.add_argument("--tags", type=lambda s: s.split(","), default=[])
    p_add.add_argument("--due")

    # list
    p_list = sub.add_parser("list")
    p_list.add_argument("--status", choices=["open", "done"])
    p_list.add_argument("--tags", type=lambda s: s.split(","))
    p_list.add_argument("--due-before")
    p_list.add_argument("--sort-by", choices=["due", "created", "title"], default="due")

    # complete
    p_comp = sub.add_parser("complete")
    p_comp.add_argument("id", type=int)

    # update
    p_up = sub.add_parser("update")
    p_up.add_argument("id", type=int)
    p_up.add_argument("--title")
    p_up.add_argument("--tags", type=lambda s: s.split(","))
    p_up.add_argument("--due")

    # delete
    p_del = sub.add_parser("delete")
    p_del.add_argument("id", type=int)

    args = parser.parse_args()
    path = Path("todo.json")

    if args.cmd == "add":
        task = todo_core.add_task(path, args.title, args.tags, args.due)
        print(f"Added: {task}")
    elif args.cmd == "list":
        tasks = todo_core.list_tasks(path, args.status, args.tags, args.due_before, args.sort_by)
        for t in tasks:
            print(f"[{'x' if t['done'] else ' '}] {t['id']}: {t['title']} (tags={t['tags']}, due={t['due']})")
    elif args.cmd == "complete":
        print("Done" if todo_core.complete_task(path, args.id) else "Not found")
    elif args.cmd == "update":
        ok = todo_core.update_task(path, args.id, title=args.title, tags=args.tags, due=args.due)
        print("Updated" if ok else "Not found")
    elif args.cmd == "delete":
        print("Deleted" if todo_core.delete_task(path, args.id) else "Not found")

if __name__ == "__main__":
    main()
