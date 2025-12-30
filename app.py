"""
Simple Flask Web Application
This app demonstrates a basic Flask web service with multiple routes.
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory data store
tasks = [
    {"id": 1, "title": "Learn Jenkins", "completed": False},
    {"id": 2, "title": "Build CI/CD Pipeline", "completed": False}
]


@app.route('/')
def home():
    """Home route"""
    return jsonify({
        "message": "Welcome to the Flask Jenkins Pipeline Demo!",
        "version": "1.0.0",
        "status": "running"
    })


@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({"status": "healthy"}), 200


@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks"""
    return jsonify({"tasks": tasks}), 200


@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    task = next((task for task in tasks if task['id'] == task_id), None)
    if task:
        return jsonify(task), 200
    return jsonify({"error": "Task not found"}), 404


@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    data = request.get_json()
    if not data or 'title' not in data:
        return jsonify({"error": "Title is required"}), 400
    
    new_task = {
        "id": len(tasks) + 1,
        "title": data['title'],
        "completed": data.get('completed', False)
    }
    tasks.append(new_task)
    return jsonify(new_task), 201


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
