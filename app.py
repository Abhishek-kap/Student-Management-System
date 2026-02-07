import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os

# ---------- Main Window ----------
root = tk.Tk()
root.title("Student Management System")
root.geometry("800x500")

# ---------- Variables ----------
name_var = tk.StringVar()
roll_var = tk.StringVar()
class_var = tk.StringVar()
contact_var = tk.StringVar()
search_var = tk.StringVar()

# ---------- CSV File ----------
filename = "students.csv"

# Create file if it doesn't exist
if not os.path.isfile(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Roll No", "Class", "Contact"])

# ---------- Functions ----------
def add_student():
    name = name_var.get()
    roll = roll_var.get()
    student_class = class_var.get()
    contact = contact_var.get()

    if name == "" or roll == "":
        messagebox.showwarning("Warning", "Name and Roll No cannot be empty!")
        return

    # Check if roll already exists
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] == roll:
                messagebox.showerror("Error", "Roll No already exists!")
                return

    with open(filename, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([name, roll, student_class, contact])

    messagebox.showinfo("Success", "Student added successfully!")
    clear_fields()
    view_students()

def view_students():
    # Clear table
    for row in student_table.get_children():
        student_table.delete(row)

    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            student_table.insert("", tk.END, values=(row["Name"], row["Roll No"], row["Class"], row["Contact"]))

def clear_fields():
    name_var.set("")
    roll_var.set("")
    class_var.set("")
    contact_var.set("")

def delete_student():
    selected = student_table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Select a student to delete!")
        return

    values = student_table.item(selected, "values")
    roll = values[1]

    # Delete from CSV
    rows = []
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] != roll:
                rows.append(row)

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name","Roll No","Class","Contact"])
        writer.writeheader()
        writer.writerows(rows)

    messagebox.showinfo("Success", "Student deleted successfully!")
    view_students()
    clear_fields()

def update_student():
    selected = student_table.focus()
    if not selected:
        messagebox.showwarning("Warning", "Select a student to update!")
        return

    values = student_table.item(selected, "values")
    roll = values[1]

    rows = []
    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row["Roll No"] == roll:
                row["Name"] = name_var.get()
                row["Class"] = class_var.get()
                row["Contact"] = contact_var.get()
            rows.append(row)

    with open(filename, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Name","Roll No","Class","Contact"])
        writer.writeheader()
        writer.writerows(rows)

    messagebox.showinfo("Success", "Student updated successfully!")
    view_students()
    clear_fields()

def select_student(event):
    selected = student_table.focus()
    if selected:
        values = student_table.item(selected, "values")
        name_var.set(values[0])
        roll_var.set(values[1])
        class_var.set(values[2])
        contact_var.set(values[3])

def search_student():
    keyword = search_var.get().lower()
    for row in student_table.get_children():
        student_table.delete(row)

    with open(filename, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            if (keyword in row["Name"].lower()) or (keyword in row["Roll No"].lower()):
                student_table.insert("", tk.END, values=(row["Name"], row["Roll No"], row["Class"], row["Contact"]))

# ---------- GUI Layout ----------
# Input Frame
input_frame = tk.Frame(root)
input_frame.pack(pady=10)

tk.Label(input_frame, text="Name").grid(row=0, column=0, padx=10, pady=5)
tk.Entry(input_frame, textvariable=name_var).grid(row=0, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Roll No").grid(row=1, column=0, padx=10, pady=5)
tk.Entry(input_frame, textvariable=roll_var).grid(row=1, column=1, padx=10, pady=5)

tk.Label(input_frame, text="Class").grid(row=0, column=2, padx=10, pady=5)
tk.Entry(input_frame, textvariable=class_var).grid(row=0, column=3, padx=10, pady=5)

tk.Label(input_frame, text="Contact").grid(row=1, column=2, padx=10, pady=5)
tk.Entry(input_frame, textvariable=contact_var).grid(row=1, column=3, padx=10, pady=5)

tk.Button(input_frame, text="Add Student", width=15, command=add_student).grid(row=2, column=0, pady=10)
tk.Button(input_frame, text="Update Student", width=15, command=update_student).grid(row=2, column=1)
tk.Button(input_frame, text="Delete Student", width=15, command=delete_student).grid(row=2, column=2)
tk.Button(input_frame, text="Clear Fields", width=15, command=clear_fields).grid(row=2, column=3)

# Search
search_frame = tk.Frame(root)
search_frame.pack(pady=10)

tk.Label(search_frame, text="Search by Name/Roll No").grid(row=0, column=0, padx=5)
tk.Entry(search_frame, textvariable=search_var).grid(row=0, column=1, padx=5)
tk.Button(search_frame, text="Search", command=search_student).grid(row=0, column=2, padx=5)
tk.Button(search_frame, text="Show All", command=view_students).grid(row=0, column=3, padx=5)

# Table Frame
table_frame = tk.Frame(root)
table_frame.pack(pady=10)

student_table = ttk.Treeview(table_frame, columns=("Name", "Roll No", "Class", "Contact"), show="headings")
student_table.heading("Name", text="Name")
student_table.heading("Roll No", text="Roll No")
student_table.heading("Class", text="Class")
student_table.heading("Contact", text="Contact")
student_table.pack()

student_table.bind("<ButtonRelease-1>", select_student)

# ---------- Load Data ----------
view_students()

root.mainloop()
