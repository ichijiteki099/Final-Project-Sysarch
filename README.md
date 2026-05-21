# 🏢 Employee Management System API

A Python-based REST API for managing company employee data, built with Flask.
Developed as part of a junior developer onboarding lab exercise.

---

## 📁 Project Structure

```
employee-management-api/
│
├── app.py                  # Main entry point
├── requirements.txt        # Python dependencies
├── tests.py                # Unit tests (pytest)
├── .gitignore
├── README.md
│
├── models/
│   ├── __init__.py
│   └── employee.py         # Employee model + validation
│
├── routes/
│   ├── __init__.py
│   └── employee_routes.py  # All API route handlers
│
└── utils/
    ├── __init__.py
    └── data_store.py       # In-memory data store (mock DB)
```

---

## ⚙️ Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/employee-management-api.git
cd employee-management-api
```

### 2. Create a Virtual Environment
```bash
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (macOS/Linux)
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Server
```bash
python app.py
```

Server starts at: **http://127.0.0.1:5000**

---

## 🔗 API Endpoints

| Method   | Endpoint                     | Description                        |
|----------|------------------------------|------------------------------------|
| `GET`    | `/`                          | API info and endpoint list         |
| `GET`    | `/api/employees`             | List all employees                 |
| `GET`    | `/api/employees/<id>`        | Get employee by ID                 |
| `GET`    | `/api/employees/stats`       | Workforce statistics               |
| `GET`    | `/api/employees/search?q=`   | Search by name, email, position    |
| `POST`   | `/api/employees`             | Create a new employee              |
| `PUT`    | `/api/employees/<id>`        | Update employee details            |
| `DELETE` | `/api/employees/<id>`        | Delete an employee                 |

### Query Parameters

| Endpoint              | Param        | Example                                     |
|-----------------------|--------------|---------------------------------------------|
| `/api/employees`      | `department` | `/api/employees?department=Engineering`     |
| `/api/employees`      | `status`     | `/api/employees?status=active`              |
| `/api/employees/search` | `q`        | `/api/employees/search?q=Alice`             |
| `/api/employees/search` | `status`   | `/api/employees/search?status=on_leave`     |

---

## 📦 Request & Response Examples

### Create Employee — `POST /api/employees`

**Request Body:**
```json
{
  "first_name": "Maria",
  "last_name": "Santos",
  "email": "maria.santos@company.com",
  "department": "Engineering",
  "position": "Junior Developer",
  "salary": 58000,
  "status": "active"
}
```

**Response (201):**
```json
{
  "success": true,
  "message": "Employee created successfully.",
  "data": {
    "id": "A1B2C3D4",
    "first_name": "Maria",
    "last_name": "Santos",
    "full_name": "Maria Santos",
    "email": "maria.santos@company.com",
    "department": "Engineering",
    "position": "Junior Developer",
    "salary": 58000.0,
    "status": "active",
    "created_at": "2024-06-01T10:00:00Z",
    "updated_at": "2024-06-01T10:00:00Z"
  }
}
```

### Valid Values

| Field        | Valid Options                                                                 |
|--------------|-------------------------------------------------------------------------------|
| `department` | Engineering, Marketing, Human Resources, Finance, Operations, Sales, Legal, Design |
| `status`     | active, inactive, on_leave                                                    |

---

## ✅ Running Tests

```bash
python -m pytest tests.py -v
```

---

## 🌿 Git Workflow Guide

### Initial Setup (First Time)

```bash
# 1. Initialize git repository
git init

# 2. Add all files
git add .

# 3. Make first commit
git commit -m "feat: initial project setup — Employee Management API"

# 4. Connect to GitHub remote
git remote add origin https://github.com/YOUR_USERNAME/employee-management-api.git

# 5. Push to GitHub
git push -u origin main
```

### Feature Branch Workflow

```bash
# Create and switch to a new feature branch
git checkout -b feature/add-department-endpoint

# ... make your changes ...

# Stage specific files
git add routes/employee_routes.py

# Or stage all changes
git add .

# Commit with a descriptive message
git commit -m "feat: add department-specific filtering to employee list"

# Push the feature branch to GitHub
git push origin feature/add-department-endpoint

# Open a Pull Request on GitHub, then merge into main
```

### Common Git Commands

```bash
git status              # Check what's changed
git log --oneline       # View commit history
git diff                # See unstaged changes
git stash               # Temporarily save changes
git pull origin main    # Pull latest from GitHub
```

### Commit Message Convention

Follow the **Conventional Commits** format:

```
feat:     New feature
fix:      Bug fix
docs:     Documentation update
refactor: Code refactor (no feature change)
test:     Adding/updating tests
chore:    Build or config changes
```

**Examples:**
```
feat: add search endpoint for employees
fix: correct salary validation for zero values
docs: update README with Git workflow section
test: add unit tests for DELETE endpoint
```

---

## 👨‍💻 Author

Developed as part of a Junior Developer Lab Exercise  
Company Internal Systems Team
