import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

window = tk.Tk()
window.title("Stationery Order App")
window.geometry("500x420")

canvas = tk.Canvas(window, width=500, height=420, bg="lightblue")
canvas.pack(fill="both", expand=True)

try:
    bg = tk.PhotoImage(file="bg.png")
    canvas.create_image(0, 0, image=bg, anchor="nw")
except:
    pass

box = ttk.Frame(canvas, padding=15)
canvas.create_window(250, 210, window=box)

heading = ttk.Label(box, text="Stationery Order", font=("Arial", 15, "bold"))
heading.grid(row=0, column=0, columnspan=3, pady=10)

currency = tk.StringVar()
currency.set("USD")

items = ["Notebook", "Pen", "Pencil", "Eraser", "Ruler"]
prices = [2, 1, 1, 1, 2]
price_labels = []
qty_boxes = []

def change_currency():
    c = currency.get()
    for i in range(len(items)):
        p = prices[i] if c == "USD" else prices[i] * 85
        sym = "$" if c == "USD" else "Rs."
        price_labels[i].config(text=sym + str(p))
    get_total()

def get_total():
    c = currency.get()
    total = 0
    for i in range(len(items)):
        val = qty_boxes[i].get()
        if val == "":
            q = 0
        elif val.isdigit():
            q = int(val)
        else:
            messagebox.showerror("Error", "Enter numbers only")
            return
        
        cost = prices[i] if c == "USD" else prices[i] * 85
        total = total + (cost * q)
        
    sym = "$" if c == "USD" else "Rs."
    result_label.config(text="Total: " + sym + str(total))

r1 = ttk.Radiobutton(box, text="USD", variable=currency, value="USD", command=change_currency)
r1.grid(row=1, column=0, pady=5)

r2 = ttk.Radiobutton(box, text="INR", variable=currency, value="INR", command=change_currency)
r2.grid(row=1, column=1, pady=5)

ttk.Label(box, text="Item").grid(row=2, column=0, padx=10, pady=5)
ttk.Label(box, text="Price").grid(row=2, column=1, padx=10, pady=5)
ttk.Label(box, text="Qty").grid(row=2, column=2, padx=10, pady=5)

for i in range(len(items)):
    lbl1 = ttk.Label(box, text=items[i])
    lbl1.grid(row=i+3, column=0, padx=10, pady=4)
    
    lbl2 = ttk.Label(box, text="$" + str(prices[i]))
    lbl2.grid(row=i+3, column=1, padx=10, pady=4)
    price_labels.append(lbl2)
    
    ent = ttk.Entry(box, width=8)
    ent.insert(0, "0")
    ent.grid(row=i+3, column=2, padx=10, pady=4)
    qty_boxes.append(ent)

btn = ttk.Button(box, text="Calculate", command=get_total)
btn.grid(row=8, column=0, columnspan=3, pady=12)

result_label = ttk.Label(box, text="Total: $0", font=("Arial", 12, "bold"))
result_label.grid(row=9, column=0, columnspan=3)

window.mainloop()