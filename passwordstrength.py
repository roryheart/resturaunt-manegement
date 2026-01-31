import tkinter as tk

def check_strength():
    password = password_entry.get()
    length = len(password)

    if length == 0:
        result_label.config(text="Please enter a password")
    elif length < 6:
        result_label.config(text="Strength: Weak")
    elif length < 10:
        result_label.config(text="Strength: Medium")
    else:
        result_label.config(text="Strength: Strong")

# Main window
root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("350x200")

# Label
tk.Label(root, text="Enter Password").pack(pady=10)

# Password Entry
password_entry = tk.Entry(root, show="*")
password_entry.pack()

# Button
tk.Button(root, text="Check Strength", command=check_strength).pack(pady=15)

# Result
result_label = tk.Label(root, text="Strength: ")
result_label.pack()

# Run app
root.mainloop()
