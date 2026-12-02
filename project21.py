import tkinter as tk
from tkinter import ttk

TITLE = "Inches to Centimeters"
WIDTH = 360
HEIGHT = 240
BG = "#f4f6fb"
RESIZABLE = (False, False)
 
root = tk.Tk()
root.title(TITLE)
root.geometry(f"{WIDTH}x{HEIGHT}")
root.configure(bg=BG)
root.resizable(*RESIZABLE)
 
tk.Label(root, text="Length in inches", font=("Segoe UI", 11), bg=BG).pack(pady=(24, 4))
 
inches = tk.StringVar()
entry = ttk.Entry(root, textvariable=inches, width=14)
entry.pack()
entry.focus()
 
result = tk.Label(root, text="= 0.00 cm", font=("Segoe UI", 13, "bold"), bg=BG)
result.pack(pady=12)
 
 
def convert(event=None):
    try:
        cm = float(inches.get()) * 2.54
        result.config(text=f"= {cm:.2f} cm")
    except ValueError:
        result.config(text="Enter a number")
 
 
ttk.Button(root, text="Convert", command=convert).pack(pady=4)
root.bind("<Return>", convert)

root.mainloop()