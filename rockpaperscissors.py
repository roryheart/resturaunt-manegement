import tkinter as tk
import random

# Main window
root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("400x400")
root.resizable(False, False)

# Choices
choices = ["Rock", "Paper", "Scissors"]

# Function to play game
def play(user_choice):
    computer_choice = random.choice(choices)

    user_label.config(text="Your Choice: " + user_choice)
    computer_label.config(text="Computer Choice: " + computer_choice)

    # Decide winner
    if user_choice == computer_choice:
        result = "It's a Tie!"
    elif (
        (user_choice == "Rock" and computer_choice == "Scissors") or
        (user_choice == "Paper" and computer_choice == "Rock") or
        (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "You Win! 🎉"
    else:
        result = "Computer Wins 😢"

    result_label.config(text=result)

# Title
title_label = tk.Label(
    root,
    text="Rock Paper Scissors",
    font=("Arial", 20, "bold")
)
title_label.pack(pady=20)

# Display labels
user_label = tk.Label(root, text="Your Choice: ", font=("Arial", 12))
user_label.pack()

computer_label = tk.Label(root, text="Computer Choice: ", font=("Arial", 12))
computer_label.pack()

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 14, "bold"),
    fg="blue"
)
result_label.pack(pady=20)

# Buttons Frame
button_frame = tk.Frame(root)
button_frame.pack(pady=20)

# Buttons
rock_btn = tk.Button(
    button_frame,
    text="Rock",
    width=10,
    font=("Arial", 12),
    command=lambda: play("Rock")
)
rock_btn.grid(row=0, column=0, padx=10)

paper_btn = tk.Button(
    button_frame,
    text="Paper",
    width=10,
    font=("Arial", 12),
    command=lambda: play("Paper")
)
paper_btn.grid(row=0, column=1, padx=10)

scissors_btn = tk.Button(
    button_frame,
    text="Scissors",
    width=10,
    font=("Arial", 12),
    command=lambda: play("Scissors")
)
scissors_btn.grid(row=0, column=2, padx=10)

# Exit button
exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 12),
    bg="red",
    fg="white",
    command=root.quit
)
exit_btn.pack(pady=20)

# Run app
root.mainloop()