import json
import tempfile
from pathlib import Path
from todo_core import (
    add_task,
    list_tasks,
    complete_task,
    update_task,
    delete_task,
)


def make_todo_file(initial_tasks=None):
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".json")
    path = Path(tmp.name)
    tmp.close()

    if initial_tasks is None:
        initial_tasks = []

    path.write_text(json.dumps(initial_tasks))
    return path

def test_add_and_list():
    todo_file = make_todo_file()
    add_task(todo_file, "Write tests", tags=["dev"], due="2025-09-05")
    tasks = list_tasks(todo_file)
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Write tests"
    assert tasks[0]["done"] is False
    assert tasks[0]["tags"] == ["dev"]
    assert tasks[0]["due"] == "2025-09-05"


def test_complete_task():
    todo_file = make_todo_file()
    task = add_task(todo_file, "Do homework")
    ok = complete_task(todo_file, task["id"])
    assert ok
    tasks = list_tasks(todo_file, status="done")
    assert tasks[0]["done"] is True


def test_update_task():
    todo_file = make_todo_file()
    task = add_task(todo_file, "Initial title", tags=["old"])
    ok = update_task(todo_file, task["id"], title="New title", tags=["new"])
    assert ok
    tasks = list_tasks(todo_file)
    assert tasks[0]["title"] == "New title"
    assert tasks[0]["tags"] == ["new"]


def test_delete_task():
    todo_file = make_todo_file()
    task = add_task(todo_file, "Remove me")
    ok = delete_task(todo_file, task["id"])
    assert ok
    tasks = list_tasks(todo_file)
    assert tasks == []


def test_filter_by_tags_and_status():
    todo_file = make_todo_file()
    add_task(todo_file, "Bug fix", tags=["work", "urgent"])
    add_task(todo_file, "Grocery shopping", tags=["home"])
    add_task(todo_file, "Read book", tags=["home"])
    # complete one task
    task = add_task(todo_file, "Finish project", tags=["work"])
    complete_task(todo_file, task["id"])

    work_tasks = list_tasks(todo_file, tags=["work"])
    assert all("work" in t["tags"] for t in work_tasks)

    done_tasks = list_tasks(todo_file, status="done")
    assert all(t["done"] for t in done_tasks)


def test_sorting_by_due_and_title():
    todo_file = make_todo_file()
    add_task(todo_file, "C task", due="2025-09-10")
    add_task(todo_file, "A task", due="2025-09-01")
    add_task(todo_file, "B task", due="2025-09-05")

    tasks = list_tasks(todo_file, sort_by="due")
    assert [t["title"] for t in tasks] == ["A task", "B task", "C task"]

    tasks = list_tasks(todo_file, sort_by="title")
    assert [t["title"] for t in tasks] == ["A task", "B task", "C task"]
