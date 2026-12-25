import tkinter as tk
import ctypes
import json

ctypes.windll.shcore.SetProcessDpiAwareness(1)

def save_data():
    data = {
        "count": tasklist.size(),
        "tasks": list(tasklist.get(0, tk.END))
    }
    with open("tasks.json", "w") as file:
        json.dump(data, file)

def add_task(event=None):
    entry = task_entry.get().strip()
    if entry != "":
        tasklist.insert(0, entry)
        task_entry.delete(0, tk.END)
        save_data()
        recount()

def complete_task():
    tasklist.delete(tk.ANCHOR)
    save_data()
    recount()

def recount():
    if tasklist.size() == 0:
        counter.config(text="Woohoo! You're all set!", fg="#00F6A6", font=("Segoe UI", 16, "bold"))
    elif tasklist.size() == 1:
        counter.config(text=f"You have a task for today!", fg="black", font=("Segoe UI", 16, "bold"))
    else:
        counter.config(text=f"You have {tasklist.size()} tasks for today!", fg="black", font=("Segoe UI", 16, "bold"))

def hover_on(event):
    add_btn.config(bg="#B4CEF6", fg="blue")
def hover_off(event):
    add_btn.config(bg="#D5E2F6", fg="black")

def hover_on2(event):
    complete_btn.config(bg="#CFF6D8", fg="#009422")
def hover_off2(event):
    complete_btn.config(bg="#E5F6E8", fg="black")

window = tk.Tk()
window.title("TaskClap")
window.geometry("600x850")
window.config(bg="#EEF3F6")

counter = tk.Label(window, bg="#EEF3F6", text="Woohoo! You're all set!", font=("Segoe UI", 16))
counter.pack(pady=(20,0), ipady=5, ipadx=5)

task_entry = tk.Entry(window, font=("Segoe UI", 16))
task_entry.pack(pady=20)
task_entry.bind("<Return>", add_task)

frame = tk.Frame(window, bg="#EEF3F6")
frame.pack()

add_btn = tk.Button(
    frame,
    bg="#D5E2F6",
    text="Add Task",
    font=("Segoe UI", 16),
    relief="flat",
    command=add_task
)
add_btn.pack(side="left", padx=5)
add_btn.bind("<Enter>", hover_on)
add_btn.bind("<Leave>", hover_off)

complete_btn = tk.Button(
    frame,
    bg="#E5F6E8",
    text="Complete Selected",
    font=("Segoe UI", 16),
    relief="flat",
    command=complete_task
)
complete_btn.pack(side="left")
complete_btn.bind("<Enter>", hover_on2)
complete_btn.bind("<Leave>", hover_off2)

tasklist = tk.Listbox(
    window,
    font=("Segoe UI", 16),
    selectbackground="gray50"
)
tasklist.pack(padx=20, pady=20)

try:
    with open("tasks.json", "r") as file:
        saved = json.load(file)
        for item in saved["tasks"]:
            tasklist.insert(tk.END, item)
        recount()
        
except (FileNotFoundError, json.JSONDecodeError):
    pass

window.mainloop()
