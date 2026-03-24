from flask import Flask, render_template, request, redirect
import json
from datetime import datetime, timedelta

app = Flask(__name__)
FILE = "tasks.json"

# Load tasks
def load_tasks():
    try:
        with open(FILE, "r") as f:
            return json.load(f)
    except:
        return []

# Save tasks
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# Home page
@app.route("/")
def index():
    tasks = load_tasks()
    return render_template("index.html", tasks=tasks)

# Add task
@app.route("/add", methods=["POST"])
def add():
    tasks = load_tasks()

    new_task = {
        "title": request.form["title"],
        "priority": request.form["priority"],
        "due_date": request.form["due_date"],
        "completed": False
    }

    tasks.append(new_task)
    save_tasks(tasks)
    return redirect("/")

# Complete task
@app.route("/complete/<int:index>")
def complete(index):
    tasks = load_tasks()
    tasks[index]["completed"] = True
    save_tasks(tasks)
    return redirect("/")

# Edit page (show form with old data)
@app.route("/edit/<int:index>")
def edit(index):
    tasks = load_tasks()
    task = tasks[index]
    return render_template("edit.html", task=task, index=index)


# Update task after editing
@app.route("/update/<int:index>", methods=["POST"])
def update(index):
    tasks = load_tasks()

    tasks[index]["title"] = request.form["title"]
    tasks[index]["priority"] = request.form["priority"]
    tasks[index]["due_date"] = request.form["due_date"]

    save_tasks(tasks)
    return redirect("/")


# Delete task
@app.route("/delete/<int:index>")
def delete(index):
    tasks = load_tasks()
    tasks.pop(index)
    save_tasks(tasks)
    return redirect("/")

# Due within 3 days
@app.route("/due")
def due():
    tasks = load_tasks()
    today = datetime.today().date()
    upcoming = today + timedelta(days=3)

    due_tasks = []
    for t in tasks:
        try:
            due_date = datetime.strptime(t["due_date"], "%Y-%m-%d").date()
            if today <= due_date <= upcoming and not t["completed"]:
                due_tasks.append(t)
        except:
            pass

    return render_template("index.html", tasks=due_tasks)

# Run app
if __name__ == "__main__":
    app.run(debug=True)