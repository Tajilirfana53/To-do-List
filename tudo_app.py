import tkinter as tk
from tkinter import messagebox, simpledialog
import os

# File to store tasks
TASK_FILE = 'tasks.txt'

# Load tasks from file
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, 'r') as file:
            return [line.strip() for line in file.readlines()]
    return []

# Save tasks to file
def save_tasks():
    with open(TASK_FILE, 'w') as file:
        for task in tasks:
            file.write(task + '\n')

# Add new task
def add_task():
    task = simpledialog.askstring("New Task", "Enter your task:")
    if task:
        tasks.append(task)
        update_task_list()
        save_tasks()

# Delete selected task
def delete_task():
    selected = task_listbox.curselection()
    if selected:
        index = selected[0]
        tasks.pop(index)
        update_task_list()
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Select a task to delete.")

# Mark task as done
def mark_done():
    selected = task_listbox.curselection()
    if selected:
        index = selected[0]
        tasks[index] = tasks[index] + " ✅"
        update_task_list()
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Select a task to mark done.")

# Update listbox display
def update_task_list():
    task_listbox.delete(0, tk.END)
    for task in tasks:
        task_listbox.insert(tk.END, task)

# Main Window
window = tk.Tk()
window.title("🌟 Attractive To-Do List App 🌟")
window.geometry("400x500")
window.configure(bg="#f0f8ff")

# Task Listbox
task_listbox = tk.Listbox(window, font=('Arial', 14), bg="#ffffff", fg="#333333")
task_listbox.pack(pady=20, fill=tk.BOTH, expand=True)

# Buttons Frame
button_frame = tk.Frame(window, bg="#f0f8ff")
button_frame.pack(pady=10)

btn_add = tk.Button(button_frame, text="➕ Add Task", bg="#4CAF50", fg="white", width=12, command=add_task)
btn_add.grid(row=0, column=0, padx=5)

btn_delete = tk.Button(button_frame, text="🗑️ Delete Task", bg="#f44336", fg="white", width=12, command=delete_task)
btn_delete.grid(row=0, column=1, padx=5)

btn_done = tk.Button(button_frame, text="✅ Mark Done", bg="#2196F3", fg="white", width=12, command=mark_done)
btn_done.grid(row=0, column=2, padx=5)

# Initialize tasks
tasks = load_tasks()
update_task_list()

# Run the App
window.mainloop()
