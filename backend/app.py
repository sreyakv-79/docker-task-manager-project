from flask import Flask, jsonify, request
from flask_cors import CORS
import psycopg2

app = Flask(__name__)
CORS(app)

connection = psycopg2.connect(
    host="postgres-db",
    database="taskdb",
    user="admin",
    password="admin"
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS tasks(
id SERIAL PRIMARY KEY,
task VARCHAR(255)
)
""")

connection.commit()


# Get all tasks
@app.route('/tasks', methods=['GET'])
def get_tasks():

    cursor.execute("SELECT * FROM tasks")

    tasks = cursor.fetchall()

    task_list=[]

    for task in tasks:
        task_list.append({
            "id":task[0],
            "task":task[1]
        })

    return jsonify(task_list)


# Add task
@app.route('/tasks', methods=['POST'])
def add_task():

    data=request.json

    cursor.execute(
        "INSERT INTO tasks(task) VALUES(%s)",
        (data["task"],)
    )

    connection.commit()

    return jsonify({"message":"Task Added"})


# Delete task
@app.route('/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):

    cursor.execute(
        "DELETE FROM tasks WHERE id=%s",
        (id,)
    )

    connection.commit()

    return jsonify({"message":"Task Deleted"})


if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
