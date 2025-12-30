"""
Unit tests for the Flask application
"""

import pytest
import json
from app import app, tasks


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_home_route(client):
    """Test the home route"""
    response = client.get('/')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'message' in data
    assert data['status'] == 'running'
    assert data['version'] == '1.0.0'


def test_health_check(client):
    """Test the health check endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'


def test_get_tasks(client):
    """Test getting all tasks"""
    response = client.get('/api/tasks')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert 'tasks' in data
    assert isinstance(data['tasks'], list)


def test_get_specific_task(client):
    """Test getting a specific task"""
    response = client.get('/api/tasks/1')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == 1
    assert 'title' in data


def test_get_nonexistent_task(client):
    """Test getting a task that doesn't exist"""
    response = client.get('/api/tasks/999')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert 'error' in data


def test_create_task(client):
    """Test creating a new task"""
    new_task = {"title": "Test Task", "completed": False}
    response = client.post('/api/tasks',
                          data=json.dumps(new_task),
                          content_type='application/json')
    assert response.status_code == 201
    data = json.loads(response.data)
    assert data['title'] == 'Test Task'
    assert 'id' in data


def test_create_task_missing_title(client):
    """Test creating a task without a title"""
    response = client.post('/api/tasks',
                          data=json.dumps({}),
                          content_type='application/json')
    assert response.status_code == 400
    data = json.loads(response.data)
    assert 'error' in data
