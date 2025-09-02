import pytest,requests

def test_get_tasks():
    url="http://localhost:5000/tasks"
    response = requests.get(url)
    assert response.status_code == 200
