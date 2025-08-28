import json
from typing import Optional, List
from pathlib import Path
from datetime import datetime

DATE_FMT = "%Y-%m-%d"

def load(path: str | Path) -> list[dict]:
    p = Path(path)
    if not p.exists():
        return []
    return json.loads(p.read_text())

def save(path: str | Path, tasks: list[dict]) -> None:
    Path(path).write_text(json.dumps(tasks, indent=2))

def next_id(tasks: list[dict]) -> int:
    return (max([t["id"] for t in tasks], default=0) + 1)

def add_task(path, title: str, tags: Optional[List[str]]=None, due: Optional[str]=None) -> dict:
    tasks = load(path)
    task = {
        "id": next_id(tasks),
        "title": title,
        "done": False,
        "tags": tags or [],
        "due": due,
        "created_at": datetime.utcnow().isoformat()
    }
    if due:
        try:
            datetime.strptime(due, DATE_FMT)
        except ValueError:
            raise ValueError(f"Invalid due date format, expected {DATE_FMT}")
    tasks.append(task)
    save(path, tasks)
    return task

def complete_task(path, task_id: int) -> bool:
    tasks = load(path)
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save(path, tasks)
            return True
    return False

def update_task(path, task_id: int, **fields) -> bool:
    tasks = load(path)
    for t in tasks:
        if t["id"] == task_id:
            for k in ["title", "tags", "due"]:
                if k in fields:
                    if k == "due" and fields[k]:
                        datetime.strptime(fields[k], DATE_FMT)  
                    t[k] = fields[k]
            save(path, tasks)
            return True
    return False

def delete_task(path, task_id: int) -> bool:
    tasks = load(path)
    new_tasks = []
    for t in tasks:
        if t["id"] != task_id:
            new_tasks.append(t)
    if len(new_tasks) == len(tasks):
        return False
    save(path, new_tasks)
    return True

def list_tasks(path, status=None, tags=None, due_before=None, sort_by="due") -> list[dict]:
    tasks = load(path)

    if status == "open":
        tasks = [t for t in tasks if not t["done"]]
    elif status == "done":
        tasks = [t for t in tasks if t["done"]]
    if tags:
        filtered = []
        for t in tasks:
            match = True
            for tag in tags:
                if tag not in t["tags"]:
                    match = False
                    break
            if match:
                filtered.append(t)
        tasks = filtered

    if due_before:
        cutoff = datetime.strptime(due_before, DATE_FMT).date()
        tasks = [t for t in tasks if t["due"] and datetime.strptime(t["due"], DATE_FMT).date() <= cutoff]
        
    keyfunc = {
        "due": lambda t: (t["due"] or "9999-12-31", t["id"]),
        "created": lambda t: (t["created_at"], t["id"]),
        "title": lambda t: (t["title"].lower(), t["id"])
    }[sort_by]
    return sorted(tasks, key=keyfunc)