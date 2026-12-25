"""A to-do list CLI backed by a JSON file."""
import argparse, json, os
FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "todos.json")
def load(): return json.load(open(FILE)) if os.path.exists(FILE) else []
def save(t): json.dump(t, open(FILE, "w"), indent=2)
def show(tasks):
    if not tasks: print("No tasks. Enjoy your day!"); return
    for i, t in enumerate(tasks, 1):
        print(f"{i}. [{'x' if t['done'] else ' '}] {t['title']}")
if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--demo", action="store_true")
    sub = ap.add_subparsers(dest="cmd")
    sub.add_parser("list"); p=sub.add_parser("add"); p.add_argument("title")
    p=sub.add_parser("done"); p.add_argument("index", type=int)
    p=sub.add_parser("delete"); p.add_argument("index", type=int)
    a = ap.parse_args()
    if a.demo:
        show([{"title":"Revise Python DSA","done":True},{"title":"Record Preply intro video","done":False}]); raise SystemExit
    tasks = load()
    if a.cmd == "add": tasks.append({"title": a.title, "done": False}); save(tasks)
    elif a.cmd == "done" and 1 <= a.index <= len(tasks): tasks[a.index-1]["done"] = True; save(tasks)
    elif a.cmd == "delete" and 1 <= a.index <= len(tasks): tasks.pop(a.index-1); save(tasks)
    show(tasks)
