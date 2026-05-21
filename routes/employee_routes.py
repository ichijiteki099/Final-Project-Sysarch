"""
Employee Routes
Defines all REST API endpoints for the Employee Management System.

Endpoints:
  GET    /api/employees           - List all employees (with optional filters)
  GET    /api/employees/stats     - Get workforce statistics
  GET    /api/employees/search    - Search employees
  GET    /api/employees/<id>      - Get single employee
  POST   /api/employees           - Create employee
  PUT    /api/employees/<id>      - Full update of employee
  DELETE /api/employees/<id>      - Delete employee
"""

from flask import Blueprint, jsonify, request
from models.employee import Employee
import utils.data_store as db

employee_bp = Blueprint('employees', __name__)


# ─────────────────────────────────────────
# GET /api/employees
# ─────────────────────────────────────────
@employee_bp.route('', methods=['GET'])
def get_all_employees():
    """Return all employees. Optional query params: department, status."""
    department = request.args.get('department')
    status = request.args.get('status')

    if department or status:
        employees = db.search(department=department, status=status)
    else:
        employees = db.get_all()

    return jsonify({
        "success": True,
        "count": len(employees),
        "data": employees
    }), 200


# ─────────────────────────────────────────
# GET /api/employees/stats
# ─────────────────────────────────────────
@employee_bp.route('/stats', methods=['GET'])
def get_stats():
    """Return aggregate statistics about the workforce."""
    stats = db.get_stats()
    return jsonify({
        "success": True,
        "data": stats
    }), 200


# ─────────────────────────────────────────
# GET /api/employees/search?q=...
# ─────────────────────────────────────────
@employee_bp.route('/search', methods=['GET'])
def search_employees():
    """Search employees by name, position, email, department, or status."""
    query = request.args.get('q', '').strip()
    department = request.args.get('department')
    status = request.args.get('status')

    if not query and not department and not status:
        return jsonify({
            "success": False,
            "message": "Provide at least one search parameter: q, department, or status."
        }), 400

    results = db.search(query=query, department=department, status=status)

    return jsonify({
        "success": True,
        "count": len(results),
        "data": results
    }), 200


# ─────────────────────────────────────────
# GET /api/employees/<id>
# ─────────────────────────────────────────
@employee_bp.route('/<string:employee_id>', methods=['GET'])
def get_employee(employee_id):
    """Return a single employee by ID."""
    employee = db.get_by_id(employee_id)

    if not employee:
        return jsonify({
            "success": False,
            "message": f"Employee with ID '{employee_id}' not found."
        }), 404

    return jsonify({
        "success": True,
        "data": employee
    }), 200


# ─────────────────────────────────────────
# POST /api/employees
# ─────────────────────────────────────────
@employee_bp.route('', methods=['POST'])
def create_employee():
    """Create a new employee record."""
    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "Request body must be valid JSON."
        }), 400

    is_valid, errors = Employee.validate(data)
    if not is_valid:
        return jsonify({
            "success": False,
            "message": "Validation failed.",
            "errors": errors
        }), 422

    # Check for duplicate email
    existing = db.search(query=data['email'])
    if any(e['email'].lower() == data['email'].lower() for e in existing):
        return jsonify({
            "success": False,
            "message": f"An employee with email '{data['email']}' already exists."
        }), 409

    new_employee = db.create(data)

    return jsonify({
        "success": True,
        "message": "Employee created successfully.",
        "data": new_employee
    }), 201


# ─────────────────────────────────────────
# PUT /api/employees/<id>
# ─────────────────────────────────────────
@employee_bp.route('/<string:employee_id>', methods=['PUT'])
def update_employee(employee_id):
    """Update an existing employee's information."""
    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "Request body must be valid JSON."
        }), 400

    # Check employee exists
    existing = db.get_by_id(employee_id)
    if not existing:
        return jsonify({
            "success": False,
            "message": f"Employee with ID '{employee_id}' not found."
        }), 404

    is_valid, errors = Employee.validate(data, partial=True)
    if not is_valid:
        return jsonify({
            "success": False,
            "message": "Validation failed.",
            "errors": errors
        }), 422

    updated = db.update(employee_id, data)

    return jsonify({
        "success": True,
        "message": "Employee updated successfully.",
        "data": updated
    }), 200


# ─────────────────────────────────────────
# DELETE /api/employees/<id>
# ─────────────────────────────────────────
@employee_bp.route('/<string:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):
    """Delete an employee record by ID."""
    existing = db.get_by_id(employee_id)
    if not existing:
        return jsonify({
            "success": False,
            "message": f"Employee with ID '{employee_id}' not found."
        }), 404

    db.delete(employee_id)

    return jsonify({
        "success": True,
        "message": f"Employee '{existing['full_name']}' (ID: {employee_id}) deleted successfully."
    }), 200
