"""
Unit Tests - Employee Management API
Run with: python -m pytest tests.py -v
"""

import pytest
import json
from app import app
from utils.data_store import initialize_data, employees_db


@pytest.fixture(autouse=True)
def reset_data():
    """Reset in-memory DB before each test."""
    employees_db.clear()
    initialize_data()
    yield
    employees_db.clear()


@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


# ─── Root ────────────────────────────────
class TestRoot:
    def test_root_returns_200(self, client):
        res = client.get('/')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert "endpoints" in data


# ─── GET All Employees ────────────────────
class TestGetAllEmployees:
    def test_get_all_returns_list(self, client):
        res = client.get('/api/employees')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert data['success'] is True
        assert data['count'] == 8

    def test_filter_by_department(self, client):
        res = client.get('/api/employees?department=Engineering')
        data = json.loads(res.data)
        assert data['success'] is True
        assert all(e['department'] == 'Engineering' for e in data['data'])

    def test_filter_by_status(self, client):
        res = client.get('/api/employees?status=inactive')
        data = json.loads(res.data)
        assert all(e['status'] == 'inactive' for e in data['data'])


# ─── GET Single Employee ──────────────────
class TestGetEmployee:
    def test_get_existing_employee(self, client):
        res = client.get('/api/employees/EMP001')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert data['data']['id'] == 'EMP001'

    def test_get_nonexistent_employee(self, client):
        res = client.get('/api/employees/INVALID')
        assert res.status_code == 404
        data = json.loads(res.data)
        assert data['success'] is False


# ─── POST Create Employee ─────────────────
class TestCreateEmployee:
    def test_create_valid_employee(self, client):
        payload = {
            "first_name": "Jane",
            "last_name": "Doe",
            "email": "jane.doe@company.com",
            "department": "Engineering",
            "position": "Junior Developer",
            "salary": 55000
        }
        res = client.post('/api/employees',
                          data=json.dumps(payload),
                          content_type='application/json')
        assert res.status_code == 201
        data = json.loads(res.data)
        assert data['success'] is True
        assert data['data']['email'] == 'jane.doe@company.com'

    def test_create_missing_fields(self, client):
        payload = {"first_name": "Jane"}
        res = client.post('/api/employees',
                          data=json.dumps(payload),
                          content_type='application/json')
        assert res.status_code == 422
        data = json.loads(res.data)
        assert data['success'] is False
        assert 'errors' in data

    def test_create_invalid_department(self, client):
        payload = {
            "first_name": "Jane", "last_name": "Doe",
            "email": "j@company.com", "department": "Alien Division",
            "position": "Analyst", "salary": 50000
        }
        res = client.post('/api/employees',
                          data=json.dumps(payload),
                          content_type='application/json')
        assert res.status_code == 422

    def test_create_duplicate_email(self, client):
        payload = {
            "first_name": "Alice2", "last_name": "Reyes",
            "email": "alice.reyes@company.com",
            "department": "Engineering", "position": "Dev", "salary": 70000
        }
        res = client.post('/api/employees',
                          data=json.dumps(payload),
                          content_type='application/json')
        assert res.status_code == 409


# ─── PUT Update Employee ──────────────────
class TestUpdateEmployee:
    def test_update_salary(self, client):
        payload = {"salary": 100000}
        res = client.put('/api/employees/EMP001',
                         data=json.dumps(payload),
                         content_type='application/json')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert data['data']['salary'] == 100000.0

    def test_update_nonexistent_employee(self, client):
        res = client.put('/api/employees/GHOST',
                         data=json.dumps({"salary": 50000}),
                         content_type='application/json')
        assert res.status_code == 404

    def test_update_invalid_status(self, client):
        payload = {"status": "flying"}
        res = client.put('/api/employees/EMP001',
                         data=json.dumps(payload),
                         content_type='application/json')
        assert res.status_code == 422


# ─── DELETE Employee ──────────────────────
class TestDeleteEmployee:
    def test_delete_existing_employee(self, client):
        res = client.delete('/api/employees/EMP001')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert data['success'] is True

        # Confirm it's gone
        res2 = client.get('/api/employees/EMP001')
        assert res2.status_code == 404

    def test_delete_nonexistent_employee(self, client):
        res = client.delete('/api/employees/GHOST')
        assert res.status_code == 404


# ─── Search ───────────────────────────────
class TestSearch:
    def test_search_by_name(self, client):
        res = client.get('/api/employees/search?q=Alice')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert data['count'] >= 1
        assert any('Alice' in e['first_name'] for e in data['data'])

    def test_search_no_params(self, client):
        res = client.get('/api/employees/search')
        assert res.status_code == 400


# ─── Stats ────────────────────────────────
class TestStats:
    def test_stats_endpoint(self, client):
        res = client.get('/api/employees/stats')
        assert res.status_code == 200
        data = json.loads(res.data)
        assert 'total_employees' in data['data']
        assert 'average_salary' in data['data']
        assert data['data']['total_employees'] == 8
