import tkinter as tk
from tkinter import messagebox
import sqlite3

# Create database
conn = sqlite3.connect("employee.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    designation TEXT,
    salary REAL,
    phone TEXT
)
""")

conn.commit()


# Add employee
def add_employee():
    try:
        emp_id = int(id_entry.get())
        name = name_entry.get()
        department = dept_entry.get()
        designation = desig_entry.get()
        salary = float(salary_entry.get())
        phone = phone_entry.get()

        if name == "" or department == "" or designation == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        cursor.execute(
            "INSERT INTO employees VALUES (?, ?, ?, ?, ?, ?)",
            (emp_id, name, department, designation, salary, phone)
        )

        conn.commit()

        messagebox.showinfo("Success", "Employee added successfully")
        clear_fields()

    except ValueError:
        messagebox.showerror("Error", "Enter valid ID and salary")

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Employee ID already exists")


# View employees
def view_employees():
    listbox.delete(0, tk.END)

    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()

    for employee in records:
        listbox.insert(tk.END, employee)


# Search employee
def search_employee():
    listbox.delete(0, tk.END)

    emp_id = id_entry.get()

    cursor.execute(
        "SELECT * FROM employees WHERE id = ?",
        (emp_id,)
    )

    record = cursor.fetchone()

    if record:
        listbox.insert(tk.END, record)
    else:
        messagebox.showinfo("Search", "Employee not found")


# Load employee details
def load_employee():
    emp_id = id_entry.get()

    cursor.execute(
        "SELECT * FROM employees WHERE id = ?",
        (emp_id,)
    )

    record = cursor.fetchone()

    if record:

        # Display name
        name_entry.delete(0, tk.END)
        name_entry.insert(0, record[1])

        # Display department
        dept_entry.delete(0, tk.END)
        dept_entry.insert(0, record[2])

        # Display designation
        desig_entry.delete(0, tk.END)
        desig_entry.insert(0, record[3])

        # Display salary
        salary_entry.delete(0, tk.END)
        salary_entry.insert(0, record[4])

        # Display phone
        phone_entry.delete(0, tk.END)
        phone_entry.insert(0, record[5])

    else:
        messagebox.showerror("Error", "Employee not found")


# Update employee
def update_employee():
    try:
        emp_id = int(id_entry.get())
        name = name_entry.get()
        department = dept_entry.get()
        designation = desig_entry.get()
        salary = float(salary_entry.get())
        phone = phone_entry.get()

        cursor.execute("""
        UPDATE employees
        SET name=?, department=?, designation=?, salary=?, phone=?
        WHERE id=?
        """,
        (name, department, designation, salary, phone, emp_id))

        conn.commit()

        if cursor.rowcount > 0:
            messagebox.showinfo("Success", "Employee updated")
            view_employees()
        else:
            messagebox.showerror("Error", "Employee not found")

    except ValueError:
        messagebox.showerror("Error", "Enter valid ID and salary")


# Delete employee
def delete_employee():
    emp_id = id_entry.get()

    cursor.execute(
        "DELETE FROM employees WHERE id=?",
        (emp_id,)
    )

    conn.commit()

    if cursor.rowcount > 0:
        messagebox.showinfo("Success", "Employee deleted")
        clear_fields()
        view_employees()
    else:
        messagebox.showerror("Error", "Employee not found")


# Clear fields
def clear_fields():
    id_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    dept_entry.delete(0, tk.END)
    desig_entry.delete(0, tk.END)
    salary_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)


# Main window
root = tk.Tk()
root.title("Employee Management System")
root.geometry("750x550")


# Title
title = tk.Label(
    root,
    text="Employee Management System",
    font=("Arial", 20, "bold")
)

title.pack(pady=15)


# Input frame
frame = tk.Frame(root)
frame.pack()


# Employee ID
tk.Label(
    frame,
    text="Employee ID"
).grid(row=0, column=0, padx=10, pady=5)

id_entry = tk.Entry(frame)
id_entry.grid(row=0, column=1)


# Name
tk.Label(
    frame,
    text="Name"
).grid(row=1, column=0, padx=10, pady=5)

name_entry = tk.Entry(frame)
name_entry.grid(row=1, column=1)


# Department
tk.Label(
    frame,
    text="Department"
).grid(row=2, column=0, padx=10, pady=5)

dept_entry = tk.Entry(frame)
dept_entry.grid(row=2, column=1)


# Designation
tk.Label(
    frame,
    text="Designation"
).grid(row=3, column=0, padx=10, pady=5)

desig_entry = tk.Entry(frame)
desig_entry.grid(row=3, column=1)


# Salary
tk.Label(
    frame,
    text="Salary"
).grid(row=4, column=0, padx=10, pady=5)

salary_entry = tk.Entry(frame)
salary_entry.grid(row=4, column=1)


# Phone
tk.Label(
    frame,
    text="Phone"
).grid(row=5, column=0, padx=10, pady=5)

phone_entry = tk.Entry(frame)
phone_entry.grid(row=5, column=1)


# Buttons
button_frame = tk.Frame(root)
button_frame.pack(pady=15)


# Add button
tk.Button(
    button_frame,
    text="Add Employee",
    command=add_employee
).grid(row=0, column=0, padx=5)


# View button
tk.Button(
    button_frame,
    text="View Employees",
    command=view_employees
).grid(row=0, column=1, padx=5)


# Search button
tk.Button(
    button_frame,
    text="Search",
    command=search_employee
).grid(row=0, column=2, padx=5)


# Load Employee button
tk.Button(
    button_frame,
    text="Load Employee",
    command=load_employee
).grid(row=0, column=3, padx=5)


# Update button
tk.Button(
    button_frame,
    text="Update",
    command=update_employee
).grid(row=0, column=4, padx=5)


# Delete button
tk.Button(
    button_frame,
    text="Delete",
    command=delete_employee
).grid(row=0, column=5, padx=5)


# Clear button
tk.Button(
    button_frame,
    text="Clear",
    command=clear_fields
).grid(row=1, column=2, padx=5, pady=5)


# Display area
listbox = tk.Listbox(
    root,
    width=100,
    height=15
)

listbox.pack(pady=10)


# Start GUI
root.mainloop()
