from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)
DATA_FILE = "students.json"


def load_students():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=2)


@app.route("/")
def index():
    students = load_students()
    return render_template("index.html", students=students, search_group="")


@app.route("/add", methods=["POST"])
def add():
    students = load_students()
    students.append({
        "name": request.form.get("name"),
        "group": request.form.get("group"),
        "grade": request.form.get("grade"),
    })
    save_students(students)
    return redirect(url_for("index"))


@app.route("/delete/<int:index>", methods=["POST"])
def delete(index):
    students = load_students()
    if 0 <= index < len(students):
        students.pop(index)
        save_students(students)
    return redirect(url_for("index"))


@app.route("/search")
def search():
    group = request.args.get("group", "")
    students = load_students()
    if group:
        students = [s for s in students if group.lower() in s["group"].lower()]
    return render_template("index.html", students=students, search_group=group)


if __name__ == "__main__":
    app.run(debug=True)