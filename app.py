"""
Employee Management System - Main Application Entry Point
Company Internal Backend API
"""

from flask import Flask, jsonify
from routes.employee_routes import employee_bp
from utils.data_store import initialize_data

app = Flask(__name__)
app.config['JSON_SORT_KEYS'] = False

# Register Blueprints
app.register_blueprint(employee_bp, url_prefix='/api/employees')

# Initialize sample data on startup
initialize_data()


@app.route('/', methods=['GET'])
def index():
    """API root - returns available endpoints."""
    return jsonify({
        "message": "Welcome to the Employee Management API",
        "version": "1.0.0",
        "endpoints": {
            "GET    /api/employees":           "List all employees",
            "GET    /api/employees/<id>":      "Get employee by ID",
            "POST   /api/employees":           "Create a new employee",
            "PUT    /api/employees/<id>":      "Update an employee",
            "DELETE /api/employees/<id>":      "Delete an employee",
            "GET    /api/employees/search":    "Search employees by name or department"
        }
    }), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({"error": "Resource not found"}), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({"error": "Method not allowed"}), 405


@app.errorhandler(500)
def internal_error(error):
    return jsonify({"error": "Internal server error"}), 500


if __name__ == '__main__':
    print("🚀 Starting Employee Management API...")
    print("📡 Server running at http://127.0.0.1:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
