import tkinter as tk
from tkinter import messagebox
import json
import os

# File to store tasks
TASKS_FILE = "tasks.json"
tasks = []

# -------- Functions --------
def load_tasks():
    """Load tasks from JSON file if available"""
    global tasks
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            tasks = json.load(f)
            for task in tasks:
                listbox.insert(tk.END, task)

def save_tasks():
    """Save tasks to JSON file"""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f)

def add_task():
    """Add a new task"""
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

def delete_task():
    """Delete the selected task"""
    try:
        selected_task = listbox.curselection()[0]
        listbox.delete(selected_task)
        tasks.pop(selected_task)
        save_tasks()
    except:
        messagebox.showwarning("Warning", "Please select a task to delete.")

def update_task():
    """Update the selected task"""
    try:
        selected_task = listbox.curselection()[0]
        new_task = task_entry.get()
        if new_task != "":
            tasks[selected_task] = new_task
            listbox.delete(selected_task)
            listbox.insert(selected_task, new_task)
            task_entry.delete(0, tk.END)
            save_tasks()
        else:
            messagebox.showwarning("Warning", "Task cannot be empty!")
    except:
        messagebox.showwarning("Warning", "Please select a task to update.")

# -------- GUI Window --------
root = tk.Tk()
root.title("To-Do List App")
root.geometry("350x450")
root.config(bg="#f0f0f0")

# Title Label
title_label = tk.Label(root, text="To-Do List", font=("Arial", 16, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

# Input field
task_entry = tk.Entry(root, width=25, font=("Arial", 12))
task_entry.pack(pady=10)

# Buttons
add_button = tk.Button(root, text="Add Task", width=15, command=add_task, bg="#4CAF50", fg="white")
add_button.pack(pady=5)

update_button = tk.Button(root, text="Update Task", width=15, command=update_task, bg="#2196F3", fg="white")
update_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", width=15, command=delete_task, bg="#f44336", fg="white")
delete_button.pack(pady=5)

# Task listbox
listbox = tk.Listbox(root, width=35, height=12, font=("Arial", 12))
listbox.pack(pady=10)

# Load tasks when app starts
load_tasks()

# Run application
root.mainloop()
