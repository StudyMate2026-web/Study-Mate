
from flask import Flask, send_file, request, jsonify
import json
import os

app = Flask(__name__)

DATA_FILE = "data.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {"subjects": [], "tasks": []}

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

@app.route("/")
def home():
    return send_file("index.html")

@app.route("/data")
def get_data():
    return jsonify(load_data())

@app.route("/add_subject", methods=["POST"])
def add_subject():
    data = load_data()
    subject = request.json.get("subject")
    data["subjects"].append(subject)
    save_data(data)
    return jsonify({"message": "تمت إضافة المادة"})


@app.route("/add_task", methods=["POST"])
def add_task():
    data = load_data()
    task = request.json.get("task")
    due_date = request.json.get("due_date")

    data["tasks"].append({
        "name": task,
        "due_date": due_date
    })

    save_data(data)
    return jsonify({"message": "تمت إضافة التكليف"})

    

@app.route("/delete_task", methods=["POST"])
def delete_task():
    data = load_data()
    task = request.json.get("task")

    if isinstance(task, dict):
        for saved_task in data["tasks"]:
            if saved_task == task:
                data["tasks"].remove(saved_task)
                break
    elif task in data["tasks"]:
        data["tasks"].remove(task)

    save_data(data)
    return jsonify({"message": "تم حذف التكليف"})


@app.route("/delete_subject", methods=["POST"])
def delete_subject():
    data = load_data()
    subject = request.json.get("subject")

    if subject in data["subjects"]:
        data["subjects"].remove(subject)
        save_data(data)

    return jsonify({"message": "تم حذف المادة"})
if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
  
