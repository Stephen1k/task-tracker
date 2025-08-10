from flask import Blueprint, jsonify

main = Blueprint('main', __name__)

tasks = [
    {"id":1,"title":"Buy Groceries", "status":"pending"},
    {"id":2,"title":"Finish Project", "status": "completed"},
    {"id":3,"title":"Read a book", "status": "pending"},
]

@main.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify({"tasks": tasks})