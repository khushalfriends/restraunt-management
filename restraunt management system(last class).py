import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Restraunt System")
root.geometry("420x300")

menu = {
    "fries": 25,
    "burger": 40,
    "drinks": 20
    "pizza": 80
}

food = tk.StrinVar()
qty = tk.IntVar()
total = tk.StringVar()

def calculate():
    item = food.get().lower()
    quantity = qty.get()

    if item in menu:
        cost = menu[item] * quantity
        tax = cost * 0.05
        total.set(f"₹{cost + tax:.2f}")
    else:
        messagebox.showerror("Error", "Item not available!")

def reset():
    food.set("")
    qty.set(0)
    total.set("")

ttk.Label(root, text="Restraunt Management", font=("Arial", 16, "bold")).pack(pady=10)

frame = ttk.Frame(root)
frame.pack(pady=10)

ttk.Label(frame, text="Food Item").grid(row=0, column=0, padx=10, pady=5)
ttk.Entry(frame, textvariable=food, width=15).grid(row=0, column=1)

ttk.Label(frame, text="quantity").grid(row=1, column=0, padx=10, pady=5)
ttk.Entry(frame, textvariable=qty, width=15),grid(row=1, column=1)

ttk.Label()
ttk.Entry()
