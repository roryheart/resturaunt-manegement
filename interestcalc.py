import tkinter as tk
from tkinter import messagebox

def calculate_interest():
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get())
        time = float(time_entry.get())

        # Simple Interest
        simple_interest = (principal * rate * time) / 100

        # Compound Interest (annually)
        compound_interest = principal * ((1 + rate / 100) ** time) - principal

        si_result.config(text=f"Simple Interest: {simple_interest:.2f}")
        ci_result.config(text=f"Compound Interest: {compound_interest:.2f}")

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numbers.")

# Main window
root = tk.Tk()
root.title("Interest Calculator")
root.geometry("350x300")

# Labels and Entries
tk.Label(root, text="Principal Amount").pack(pady=5)
principal_entry = tk.Entry(root)
principal_entry.pack()

tk.Label(root, text="Rate of Interest (%)").pack(pady=5)
rate_entry = tk.Entry(root)
rate_entry.pack()

tk.Label(root, text="Time Period (years)").pack(pady=5)
time_entry = tk.Entry(root)
time_entry.pack()

# Calculate Button
tk.Button(root, text="Calculate", command=calculate_interest).pack(pady=15)

# Results
si_result = tk.Label(root, text="Simple Interest: ")
si_result.pack(pady=5)

ci_result = tk.Label(root, text="Compound Interest: ")
ci_result.pack(pady=5)

# Run app
root.mainloop()
