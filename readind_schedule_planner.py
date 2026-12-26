import tkinter as tk
from tkinter import messagebox

def open_planner():
    win = tk.Toplevel(root)
    win.title("Planner Window")
    win.geometry("320x250")

    tk.Label(win, text="Total Pages in Book:").pack(pady=5)
    entry_total = tk.Entry(win)
    entry_total.pack(pady=5)

    tk.Label(win, text="Pages Per Day:").pack(pady=5)
    entry_daily = tk.Entry(win)
    entry_daily.pack(pady=5)

    result_label = tk.Label(win, text="")
    result_label.pack(pady=10)

    def calculate():
        try:
            total = int(entry_total.get())
            daily = int(entry_daily.get())

            if total <= 0 or daily <= 0:
                messagebox.showerror("Error", "Please enter positive numbers.")
                return

            days = total // daily
            left = total % daily

            result_label.config(text=f"Complete Days: {days}\nRemaining Pages: {left}")

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid whole numbers only.")

    btn_calc = tk.Button(win, text="Calculate Schedule", command=calculate)
    btn_calc.pack(pady=5)

root = tk.Tk()
root.title("Reading Schedule Planner")
root.geometry("300x180")

tk.Label(root, text="Welcome to Reading Planner", font=("Arial", 12)).pack(pady=20)
tk.Button(root, text="Open Planner", command=open_planner).pack(pady=10)

root.mainloop()