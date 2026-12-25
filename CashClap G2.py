import tkinter as tk
import ctypes
import json

ctypes.windll.shcore.SetProcessDpiAwareness(1)

balance = 500

def save_data():
    data = {
        "balance": balance,
        "history": list(history_box.get(0, tk.END))
    }
    with open("cashclap_gui.json", "w") as file:
        json.dump(data, file)

def deposit():
    global balance
    try:
        amount = int(amount_entry.get())
        if amount > 0:
            balance = balance + amount
            balance_label.config(text=f"Balance: {balance} PHP", fg="green")
            history_box.insert(0, f"+{amount} PHP")
            save_data()
            amount_entry.delete(0, tk.END)
        else:
            balance_label.config(text="Enter a positive number!", fg="red")
    except ValueError:
        balance_label.config(text="Invalid number!", fg="red")

def withdraw():
    global balance
    try:
        amount = int(amount_entry.get())
        if balance >= amount > 0:
            balance = balance - amount
            balance_label.config(text=f"Balance: {balance} PHP", fg="green")
            history_box.insert(0, f"-{amount} PHP")
            save_data()
            amount_entry.delete(0, tk.END)
        elif balance < amount:
            balance_label.config(text="Insufficient balance! Try a smaller amount", fg="red")
        else:
            balance_label.config(text="Please enter a positive number!", fg="red")
    except ValueError:
        balance_label.config(text="Invalid number!", fg="red")

window = tk.Tk()
window.title("CashClap Desktop")
window.geometry("400x500")

balance_label = tk.Label(window, text=f"Balance: {balance} PHP", font=("Segoe UI", 16))
balance_label.pack(pady=20)

amount_entry = tk.Entry(window, font=("Segoe UI", 14))
amount_entry.pack(pady=10)

button_frame = tk.Frame(window)
button_frame.pack(pady=10)

deposit_btn = tk.Button(button_frame, text="Deposit", font=("Segoe UI", 12), command=deposit)
deposit_btn.pack(side="left", padx=10)

withdraw_btn = tk.Button(button_frame, text="Withdraw", font=("Segoe UI", 12), command=withdraw)
withdraw_btn.pack(side="left", padx=10)

# Create the history box in your window layout:
history_label = tk.Label(window, text="Transaction History:", font=("Segoe UI", 11))
history_label.pack(pady=(15, 5))

history_box = tk.Listbox(window, width=30, height=6, font=("Segoe UI", 11))
history_box.pack(pady=5)

try:
    with open("cashclap_gui.json", "r") as file:
        saved = json.load(file)
        balance = saved["balance"]
        balance_label.config(text=f"Balance: {balance} PHP")
        for item in saved["history"]:
            history_box.insert(tk.END, item)
except (FileNotFoundError, json.JSONDecodeError):
    pass


window.mainloop()
