import tkinter as tk
from tkinter.filedialog import askopenfilename, asksaveasfilename

def open_file():
    file_path = askopenfilename()
    if file_path != "":
        text_box.delete("1.0", tk.END)
        file = open(file_path, "r")
        content = file.read()
        text_box.insert(tk.END, content)
        file.close()

def save_file():
    file_path = asksaveasfilename(defaultextension=".txt")
    if file_path != "":
        file = open(file_path, "w")
        content = text_box.get("1.0", tk.END)
        file.write(content)
        file.close()

window = tk.Tk()
window.title("My Letter App")

open_button = tk.Button(window, text="Open Letter", command=open_file)
open_button.grid(row=0, column=0)

save_button = tk.Button(window, text="Save As", command=save_file)
save_button.grid(row=0, column=1)

text_box = tk.Text(window, width=50, height=20)
text_box.grid(row=1, column=0, columnspan=2)

window.mainloop()