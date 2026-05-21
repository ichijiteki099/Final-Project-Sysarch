"""
Data Store Utility
Simulates a simple in-memory database for the employee management system.
In a production environment, this would be replaced with a real database (e.g., PostgreSQL).
"""

from models.employee import Employee
from datetime import datetime

# In-memory "database"
employees_db = {}


def initialize_data():
    """Seed the data store with sample employees."""
    global employees_db

    sample_employees = [
        Employee("Alice",   "Reyes",    "alice.reyes@company.com",   "Engineering",      "Senior Developer",       95000, "active",   "EMP001"),
        Employee("Bruno",   "Santos",   "bruno.santos@company.com",  "Marketing",        "Marketing Manager",      78000, "active",   "EMP002"),
        Employee("Carla",   "Mendoza",  "carla.mendoza@company.com", "Human Resources",  "HR Specialist",          65000, "active",   "EMP003"),
        Employee("Diego",   "Cruz",     "diego.cruz@company.com",    "Finance",          "Financial Analyst",       72000, "on_leave", "EMP004"),
        Employee("Elena",   "Torres",   "elena.torres@company.com",  "Engineering",      "DevOps Engineer",         88000, "active",   "EMP005"),
        Employee("Felix",   "Lim",      "felix.lim@company.com",     "Sales",            "Sales Representative",    60000, "inactive", "EMP006"),
        Employee("Grace",   "Villanueva","grace.v@company.com",      "Design",           "UI/UX Designer",          82000, "active",   "EMP007"),
        Employee("Hector",  "Bautista", "hector.b@company.com",      "Operations",       "Operations Lead",         91000, "active",   "EMP008"),
    ]

    for emp in sample_employees:
        employees_db[emp.id] = emp

    print(f"✅ Initialized data store with {len(employees_db)} employees.")


def get_all():
    """Return all employees as a list of dicts."""
    return [emp.to_dict() for emp in employees_db.values()]


def get_by_id(employee_id):
    """Return a single employee dict by ID, or None."""
    emp = employees_db.get(employee_id.upper())
    return emp.to_dict() if emp else None


def create(data):
    """Create and store a new employee. Returns the new employee dict."""
    emp = Employee(
        first_name=data['first_name'],
        last_name=data['last_name'],
        email=data['email'],
        department=data['department'],
        position=data['position'],
        salary=float(data['salary']),
        status=data.get('status', 'active')
    )
    employees_db[emp.id] = emp
    return emp.to_dict()


def update(employee_id, data):
    """Update an existing employee. Returns updated dict or None if not found."""
    emp = employees_db.get(employee_id.upper())
    if not emp:
        return None

    updatable_fields = ['first_name', 'last_name', 'email', 'department', 'position', 'salary', 'status']
    for field in updatable_fields:
        if field in data and data[field] is not None:
            value = float(data[field]) if field == 'salary' else data[field]
            setattr(emp, field, value)

    emp.updated_at = datetime.utcnow().isoformat() + "Z"
    return emp.to_dict()


def delete(employee_id):
    """Delete an employee by ID. Returns True if deleted, False if not found."""
    eid = employee_id.upper()
    if eid in employees_db:
        del employees_db[eid]
        return True
    return False


def search(query=None, department=None, status=None):
    """Search employees by name, department, or status."""
    results = list(employees_db.values())

    if query:
        q = query.lower()
        results = [
            e for e in results
            if q in e.first_name.lower()
            or q in e.last_name.lower()
            or q in e.email.lower()
            or q in e.position.lower()
        ]

    if department:
        results = [e for e in results if e.department.lower() == department.lower()]

    if status:
        results = [e for e in results if e.status.lower() == status.lower()]

    return [e.to_dict() for e in results]


def get_stats():
    """Return aggregate stats about the workforce."""
    all_emps = list(employees_db.values())
    if not all_emps:
        return {}

    dept_counts = {}
    status_counts = {}
    total_salary = 0

    for e in all_emps:
        dept_counts[e.department] = dept_counts.get(e.department, 0) + 1
        status_counts[e.status] = status_counts.get(e.status, 0) + 1
        total_salary += e.salary

    return {
        "total_employees": len(all_emps),
        "average_salary": round(total_salary / len(all_emps), 2),
        "by_department": dept_counts,
        "by_status": status_counts
    }
