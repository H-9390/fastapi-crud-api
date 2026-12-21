from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from typing import Optional
app=FastAPI()
employees=[{"id":1,"name":"haritha","age":25,"department":"python"},
{"id":2,"name":"kusuma","age":26,"department":"java"},
{"id":3,"name":"kasi","age":27,"department":".net"}]
class Employee(BaseModel):
    name: str
    age: int


# GET - Get all employees
@app.get("/employees")
def get_employees():
    return employees


# POST - Add employee
@app.post("/employees")
def add_employee(employee: Employee):
    new_employee = {
        "id": len(employees) + 1,
        "name": employee.name,
        "age": employee.age
    }

    employees.append(new_employee)
    return new_employee


# PUT - Update complete employee
@app.put("/employees/{id}")
def update_employee(id: int, employee: Employee):
    for emp in employees:
        if emp["id"] == id:
            emp["name"] = employee.name
            emp["age"] = employee.age
            return emp

    raise HTTPException(status_code=404, detail="Employee not found")


# PATCH - Update only name
@app.patch("/employees/{id}")
def patch_employee(id: int, employee: dict):
    for emp in employees:
        if emp["id"] == id:
            emp.update(employee)
            return emp

    raise HTTPException(status_code=404, detail="Employee not found")


# DELETE - Delete employee
@app.delete("/employees/{id}")
def delete_employee(id: int):
    for emp in employees:
        if emp["id"] == id:
            employees.remove(emp)
            return {"message": "Employee deleted successfully"}

    raise HTTPException(status_code=404, detail="Employee not found")
