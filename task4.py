import time
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

app = FastAPI(title="Task 4 - Employee Management System")

# In-memory database
employees_db = [
    {"id": 1, "name": "Alice Johnson", "department": "Engineering", "role": "Senior Developer", "email": "alice@company.com"},
    {"id": 2, "name": "Bob Smith", "department": "HR", "role": "HR Specialist", "email": "bob@company.com"},
    {"id": 3, "name": "Charlie Davis", "department": "Finance", "role": "Financial Analyst", "email": "charlie@company.com"}
]

class EmployeeSchema(BaseModel):
    name: str
    department: str
    role: str
    email: str

# API Endpoints
@app.get("/api/employees")
def list_employees(search: str = None):
    """Search and list employee records."""
    if search:
        filtered = [
            e for e in employees_db 
            if search.lower() in e["name"].lower() or search.lower() in e["department"].lower()
        ]
        return {"total": len(filtered), "employees": filtered}
    return {"total": len(employees_db), "employees": employees_db}

@app.post("/api/employees")
def create_employee(employee: EmployeeSchema):
    """Register a new employee."""
    new_id = max([e["id"] for e in employees_db], default=0) + 1
    new_emp = {"id": new_id, **employee.dict()}
    employees_db.append(new_emp)
    return {"message": "Employee registered successfully", "employee": new_emp}

@app.delete("/api/employees/{emp_id}")
def delete_employee(emp_id: int):
    """Delete an employee record."""
    global employees_db
    employees_db = [e for e in employees_db if e["id"] != emp_id]
    return {"message": f"Employee {emp_id} deleted"}

@app.get("/api/reports")
def generate_reports():
    """Generate department breakdown reports."""
    dept_counts = {}
    for emp in employees_db:
        dept = emp["department"]
        dept_counts[dept] = dept_counts.get(dept, 0) + 1
    return {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "total_employees": len(employees_db),
        "department_distribution": dept_counts
    }

@app.get("/", response_class=HTMLResponse)
def render_dashboard():
    return """
    <!DOCTYPE html>
    <html class="dark">
    <head>
        <title>Task 4 - Employee Management System</title>
        <script src="https://cdn.tailwindcss.com"></script>
    </head>
    <body class="bg-slate-950 text-white p-8 font-sans">
        <div class="max-w-4xl mx-auto space-y-6">
            <h1 class="text-2xl font-bold text-cyan-400">Task 4: Employee Management System</h1>
            <div class="p-6 bg-slate-900 border border-slate-800 rounded-xl space-y-4">
                <h2 class="text-lg font-bold">Employee Directory</h2>
                <div id="empList" class="space-y-2 text-sm">Loading...</div>
            </div>
        </div>
        <script>
            async function load() {
                const res = await fetch('/api/employees');
                const data = await res.json();
                document.getElementById('empList').innerHTML = data.employees.map(e => `
                    <div class="p-3 bg-slate-800 rounded flex justify-between">
                        <div><strong>${e.name}</strong> (${e.role}) - <span class="text-cyan-400">${e.department}</span></div>
                        <span class="text-xs text-slate-400">${e.email}</span>
                    </div>
                `).join('');
            }
            window.onload = load;
        </script>
    </body>
    </html>
    """

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8001)