from tkinter import *
from tkinter import messagebox
import os
window = Tk()

window.title("To-Do List")

window.geometry("450x550")

window.config(bg="lightblue")
title = Label(
    window,
    text="My To-Do List",
    font=("Arial",20,"bold"),
    bg="lightblue"
)

title.pack(pady=10)
task_entry = Entry(
    window,
    width=35,
    font=("Arial",14)
)

task_entry.pack(pady=10)
task_list = Listbox(
    window,
    width=40,
    height=15,
    font=("Arial",13)
)

task_list.pack()
if os.path.exists("tasks.txt"):

    with open("tasks.txt","r") as file:

        tasks = file.readlines()

        for task in tasks:

            task_list.insert(END, task.strip())
def add_task():

    task = task_entry.get()

    if task != "":

        task_list.insert(END, task)

        task_entry.delete(0, END)

    else:

        messagebox.showwarning(
            "Warning",
            "Please enter a task."
        )
def delete_task():

    try:

        selected = task_list.curselection()

        task_list.delete(selected)

    except:

        messagebox.showwarning(
            "Warning",
            "Select a task first."
        )
def save_tasks():

    tasks = task_list.get(0, END)

    with open("tasks.txt","w") as file:

        for task in tasks:

            file.write(task+"\n")

    messagebox.showinfo(
        "Saved",
        "Tasks Saved Successfully"
    )
Button(
    window,
    text="Add Task",
    width=20,
    command=add_task
).pack(pady=5)
Button(
    window,
    text="Delete Task",
    width=20,
    command=delete_task
).pack(pady=5)
Button(
    window,
    text="Save Tasks",
    width=20,
    command=save_tasks
).pack(pady=5)
window.mainloop()