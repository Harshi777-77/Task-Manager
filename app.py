from flask import Flask, render_template, request, redirect, url_for
from backend import (
    add_task,
    complete_task,
    delete_task,
    update_task_priority,
    undo_task,
    get_tasks_sorted,
    get_completed,
    load_tasks
)

app = Flask(__name__)

@app.route("/")
def index():
    load_tasks()
    return render_template(
        "index.html",
        tasks=get_tasks_sorted(),
        completed=get_completed(),
        active_filter="all"
    )

@app.route("/add", methods=["POST"])
def add():
    task = request.form.get("task")
    priority = request.form.get("priority")
    if task:
        add_task(task, priority)
    return redirect(url_for("index"))

@app.route("/complete/<task>")
def complete(task):
    complete_task()
    return redirect(url_for("index"))

@app.route("/delete/<task>")
def delete(task):
    delete_task(task)
    return redirect(url_for("index"))

@app.route("/update", methods=["POST"])
def update():
    task = request.form.get("task")
    priority = request.form.get("priority")
    update_task_priority(task, priority)
    return redirect(url_for("index"))

@app.route("/undo")
def undo():
    undo_task()
    return redirect(url_for("index"))

@app.route("/filter/<string:filter_type>")
def filter_tasks(filter_type):
    load_tasks()
    all_tasks = get_tasks_sorted()
    filtered_tasks = []
    filtered_completed = get_completed()

    if filter_type == "all":
        filtered_tasks = all_tasks
    elif filter_type == "completed":
        filtered_tasks = []
        filtered_completed = get_completed()
    elif filter_type in ["High", "Medium", "Low"]:
        filtered_tasks = [(t, p) for t, p in all_tasks if p == filter_type]

    return render_template(
        "index.html",
        tasks=filtered_tasks,
        completed=filtered_completed,
        active_filter=filter_type
    )

if __name__ == "__main__":
    app.run(debug=True)


