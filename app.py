from flask import Flask, request, jsonify
import sqlite3
from datetime import datetime

def get_db_connection():
    return sqlite3.connect("todo.db")

def format_todo(row):
    return {
        "id": row[0],
        "title": row[1],
        "description": row[2],
        "priority": row[3],
        "due_date": row[4],
        "status": row[5],
        "created_at": row[6]
    }

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello Backend"

#Todo Create

@app.route('/todos', methods=['POST'])
def create_todo():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Request body is required"
        }), 400

    if 'title' not in data:
        return jsonify({
            "message": "Title is required"
        }), 400

   
    title = data['title']
    description = data.get('description', '')
    priority = data.get('priority', 'Medium')
    due_date = data.get('due_date', None)

    if priority not in ["High", "Medium", "Low"]:
      return jsonify({
        "message": "Priority must be High, Medium or Low"
    }), 400

    if not title.strip():
        return jsonify({
            "message": "Title cannot be empty"
        }), 400

    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO todos
        (title, description, priority, due_date, status, created_at)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (
            title,
            description,
            priority,
            due_date,
            "Not Started",
            created_at
        )
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Todo created successfully"
    }), 201

#View all Todo list

@app.route('/todos', methods=['GET'])
def get_all_todos():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM todos")

    rows = cursor.fetchall()

    conn.close()

    todos = []

    for row in rows:
     todos.append(format_todo(row))

    return jsonify(todos), 200

#View Todo by ID

@app.route('/todos/<int:id>', methods=['GET'])
def get_todo_by_id(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM todos WHERE id = ?",
        (id,)
    )

    row = cursor.fetchone()

    conn.close()

    if row is None:
        return jsonify({
            "message": "Todo not found"
        }), 404

    return jsonify(format_todo(row)), 200

#Update Todo

@app.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):

    data = request.get_json()
    
    if not data:
     return jsonify({
        "message": "Request body is required"
    }), 400

    if 'title' not in data:
     return jsonify({
        "message": "Title is required"
    }), 400

    title = data['title']
    description = data.get('description', '')
    priority = data.get('priority', 'Medium')
    due_date = data.get('due_date', None)

    if not title.strip():
     return jsonify({
        "message": "Title cannot be empty"
    }), 400

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE todos SET title = ?, description = ?,priority = ?, due_date = ? WHERE id = ?",
        (title, description, priority, due_date, id)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({
            "message": "Todo not found"
        }), 404

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Todo updated successfully"
    }), 200

#Delete Todo

@app.route('/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM todos WHERE id = ?",
        (id,)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({
            "message": "Todo not found"
        }), 404

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Todo deleted successfully"
    }), 200

#Mark Todo as Incomplete

@app.route('/todos/<int:id>/incomplete', methods=['PATCH'])
def mark_todo_incomplete(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE todos SET status = ? WHERE id = ?",
        ("Not Started", id)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({
            "message": "Todo not found"
        }), 404

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Todo marked as not started"
    }), 200


#Mark Todo Complete

@app.route('/todos/<int:id>/complete', methods=['PATCH'])
def mark_todo_complete(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE todos SET status = ? WHERE id = ?",
        ("Completed", id)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({
            "message": "Todo not found"
        }), 404

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Todo marked as completed"
    }), 200

#Mark Todo in progress

@app.route('/todos/<int:id>/start', methods=['PATCH'])
def start_todo(id):

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE todos SET status = ? WHERE id = ?",
        ("In Progress", id)
    )

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({
            "message": "Todo not found"
        }), 404

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Todo started successfully"
    }), 200


#List of Task Completed

@app.route('/todos/completed', methods=['GET'])
def get_completed_todos():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM todos WHERE status = ?",
        ("Completed",)
    )

    rows = cursor.fetchall()

    conn.close()

    todos = []

    for row in rows:
      todos.append(format_todo(row))

    return jsonify(todos), 200

#List of Tasks in Progress

@app.route('/todos/inprogress', methods=['GET'])
def get_inprogress_todos():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM todos WHERE status = ?",
        ("In Progress",)
    )

    rows = cursor.fetchall()

    conn.close()

    todos = []

    for row in rows:
      todos.append(format_todo(row))

    return jsonify(todos), 200

#List of Task Incomplete

@app.route('/todos/notstarted', methods=['GET'])
def get_not_started_todos():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM todos WHERE status = ?",
        ("Not Started",)
    )

    rows = cursor.fetchall()

    conn.close()

    todos = []

    for row in rows:
        todos.append(format_todo(row))

    return jsonify(todos), 200

#stats

@app.route('/todos/stats', methods=['GET'])
def get_todo_stats():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM todos")
    total = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM todos WHERE status = ?",
        ("Completed",)
    )
    completed = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM todos WHERE status = ?",
        ("In Progress",)
    )
    in_progress = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM todos WHERE status = ?",
        ("Not Started",)
    )
    not_started = cursor.fetchone()[0]

    conn.close()

    return jsonify({
        "total": total,
        "completed": completed,
        "in_progress": in_progress,
        "not_started": not_started
    }), 200

if __name__ == '__main__':
    app.run(debug=True)