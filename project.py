import tkinter as tk
from tkinter import messagebox
import random

# Function to determine the winner
def determine_winner(user_choice):
    options = ['rock', 'paper', 'scissors']
    computer_choice = random.choice(options)
    
    if user_choice == computer_choice:
        result = f"Tie! Both chose {user_choice}."
    elif (user_choice == 'rock' and computer_choice == 'scissors') or \
         (user_choice == 'paper' and computer_choice == 'rock') or \
         (user_choice == 'scissors' and computer_choice == 'paper'):
        result = f"You win! Computer chose {computer_choice}."
    else:
        result = f"You lose! Computer chose {computer_choice}."
    
    messagebox.showinfo("Result", result)

# Create the main window
window = tk.Tk()
window.title("Length Converter App")  # Using the title you provided
window.geometry("400x400")

# Add a label
label = tk.Label(window, text="Choose Rock, Paper, or Scissors", font=("Arial", 14))
label.pack(pady=30)

# Add buttons for user choices
rock_button = tk.Button(window, text="Rock", width=15, command=lambda: determine_winner('rock'))
rock_button.pack(pady=10)

paper_button = tk.Button(window, text="Paper", width=15, command=lambda: determine_winner('paper'))
paper_button.pack(pady=10)

scissors_button = tk.Button(window, text="Scissors", width=15, command=lambda: determine_winner('scissors'))
scissors_button.pack(pady=10)

# Run the Tkinter event loop
window.mainloop()
