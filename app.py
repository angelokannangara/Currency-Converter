import tkinter as tk
from tkinter import ttk, messagebox
import requests

def convert_currency():
    from_cur = from_currency.get().upper()
    to_cur = to_currency.get().upper()
    amount_value = amount.get()

    if not amount_value:
        messagebox.showerror("Error", "Please enter an amount.")
        return

    try:
        amount_value = float(amount_value)
    except ValueError:
        messagebox.showerror("Error", "Amount must be a number.")
        return

    try:
        url = f"https://open.er-api.com/v6/latest/{from_cur}"
        response = requests.get(url).json()

        if response["result"] != "success":
            messagebox.showerror("Error", "Invalid currency code.")
            return

        rate = response["rates"][to_cur]
        converted = amount_value * rate

        result_label.config(text=f"{amount_value} {from_cur} = {converted:.2f} {to_cur}")
    except KeyError:
        messagebox.showerror("Error", "Invalid currency code.")
    except Exception:
        messagebox.showerror("Error", "Something went wrong. Check your internet connection.")

# Create GUI window
root = tk.Tk()
root.title("Currency Converter")
root.geometry("350x250")

# Widgets
tk.Label(root, text="From Currency (e.g., USD, LKR):").pack()
from_currency = tk.Entry(root)
from_currency.pack()

tk.Label(root, text="To Currency (e.g., USD, EUR):").pack()
to_currency = tk.Entry(root)
to_currency.pack()

tk.Label(root, text="Amount:").pack()
amount = tk.Entry(root)
amount.pack()

convert_button = tk.Button(root, text="Convert", command=convert_currency)
convert_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 12, "bold"))
result_label.pack()

root.mainloop()
