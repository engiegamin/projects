import tkinter as tk
from tkinter import ttk


def main():
    window = tk.Tk()
    window.title("getting started with widgets")
    window.geometry("400x300")

    ttk.Label(
        window,
        text="Enter two numbers and click Multiply to see their product.",
        wraplength=360,
        justify="center",
    ).pack(padx=16, pady=(20, 24))

    ttk.Label(window, text="Enter the first number:").pack(padx=16, pady=(0, 6))
    first_entry = ttk.Entry(window, width=32)
    first_entry.pack(padx=16, pady=(0, 18))

    ttk.Label(window, text="Enter the second number:").pack(padx=16, pady=(0, 6))
    second_entry = ttk.Entry(window, width=32)
    second_entry.pack(padx=16, pady=(0, 18))

    ttk.Label(window, text="Result:").pack(padx=16, pady=(4, 6))
    result_box = tk.Text(window, width=32, height=2, wrap="word")
    result_box.pack(padx=16, pady=(0, 16))
    result_box.insert("1.0", "The product will appear here.")
    result_box.configure(state="disabled")

    def calculate_product():
        try:
            first = float(first_entry.get())
            second = float(second_entry.get())
            product = first * second
            result = f"Product: {product:g}"
        except ValueError:
            result = "Please enter a valid number in both boxes."

        result_box.configure(state="normal")
        result_box.delete("1.0", tk.END)
        result_box.insert("1.0", result)
        result_box.configure(state="disabled")

    ttk.Button(window, text="Multiply", command=calculate_product).pack(padx=16, pady=8)

    window.mainloop()


if __name__ == "__main__":
    main()