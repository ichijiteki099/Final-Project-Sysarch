"""
Employee Model
Defines the structure and validation for employee data.
"""

from datetime import datetime
import uuid


class Employee:
    """Represents an employee in the company system."""

    VALID_DEPARTMENTS = [
        "Engineering", "Marketing", "Human Resources",
        "Finance", "Operations", "Sales", "Legal", "Design"
    ]

    VALID_STATUSES = ["active", "inactive", "on_leave"]

    def __init__(self, first_name, last_name, email, department,
                 position, salary, status="active", employee_id=None):
        self.id = employee_id or str(uuid.uuid4())[:8].upper()
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.department = department
        self.position = position
        self.salary = salary
        self.status = status
        self.created_at = datetime.utcnow().isoformat() + "Z"
        self.updated_at = self.created_at

    def to_dict(self):
        """Serialize employee object to dictionary."""
        return {
            "id": self.id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "full_name": f"{self.first_name} {self.last_name}",
            "email": self.email,
            "department": self.department,
            "position": self.position,
            "salary": self.salary,
            "status": self.status,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }

    @staticmethod
    def validate(data, partial=False):
        """
        Validate employee data fields.
        Set partial=True for PATCH/PUT updates (not all fields required).
        Returns (is_valid: bool, errors: list)
        """
        errors = []
        required = ['first_name', 'last_name', 'email', 'department', 'position', 'salary']

        # Check required fields for full creation
        if not partial:
            for field in required:
                if field not in data or not data[field]:
                    errors.append(f"'{field}' is required.")

        # Validate email format (basic check)
        if 'email' in data and data['email']:
            if '@' not in data['email'] or '.' not in data['email'].split('@')[-1]:
                errors.append("Invalid email format.")

        # Validate department
        if 'department' in data and data['department']:
            if data['department'] not in Employee.VALID_DEPARTMENTS:
                errors.append(
                    f"Invalid department. Choose from: {', '.join(Employee.VALID_DEPARTMENTS)}"
                )

        # Validate salary
        if 'salary' in data and data['salary'] is not None:
            try:
                salary = float(data['salary'])
                if salary < 0:
                    errors.append("Salary must be a positive number.")
            except (TypeError, ValueError):
                errors.append("Salary must be a valid number.")

        # Validate status
        if 'status' in data and data['status']:
            if data['status'] not in Employee.VALID_STATUSES:
                errors.append(
                    f"Invalid status. Choose from: {', '.join(Employee.VALID_STATUSES)}"
                )

        return len(errors) == 0, errors
