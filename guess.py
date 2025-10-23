import tkinter as tk
import random

def create_number_guesser():
    """
    Create and runs a GUI number guessing game using tkinter
    """
    #Initialize the main window
    root = tk.Tk()
    root.title('Number Guessing Game')
    root.configure(bg="#f0f0f0")
    root.resizable(False, False)
    
    # __Game State Variables__
    secret_number = 0
    guess_count = 0

    # ____GUI Elements___
    title_label = tk.Label
    # Label for instructions and feedback
    message_label = tk.Label(root, text="I'm thinking of a number between 1 and 100.", font=("Arial", 24,"bold"), bg="#f0f0f0", fg="#555")
    message_label.grid(row=1,column=0, columnspan=2, pady=5)

    # Label for guess count
    count_label = tk.Label(root, text="Guess:0", font=("Arial", 12), bg="#f0f0f0", fg="#555")
    count_label.grid(row=2, column=0, columnspan=2, pady=5)

    # Entry for user input
    guess_entry = tk.Entry(root, width=10, font=("Arial", 16))
    guess_entry.grid(row=3, column=0, pady=10, sticky="e")

    # Button to submit a guess
    guess_button = tk.Button(root, text="Guess", font=("Arial", 14), command=lambda: check_guess())
    guess_button.grid(row=3, column=1, pady=10, sticky="w")

    # Button to start a new game
    new_game_button = tk.Button(root, text="New Game", font=("Arial", 14), command=lambda: new_game())
    new_game_button.grid(row=4,column=0, columnspan=2, pady=10)

    def new_game():
        """Resets the game state and starts a new round"""
        nonlocal secret_number, guess_count
        secret_number = random.randint(1, 100)
        guess_count = 0
        guess_entry.config(state="normal")
        guess_entry.delete(0, tk.END)
        message_label.config(text="I'm thinking of a number between 1 and 100.", fg="#555")
        count_label.config(text="Guess:0")
        guess_button.config(state="normal")

    def check_guess():
        """Processes the user's guess and provides feedback"""
        nonlocal guess_count
        try:
            guess = int(guess_entry.get())
            guess_count += 1
            count_label.config(text=f"Guesses: {guess_count}")
            
            if guess < secret_number:
                message_label.config(text="Too low! Try a higher number.", fg="orange")
            elif guess > secret_number:
                message_label.config(text="Too high! Try a lower number.", fg="orange")
            else:
                message_label.config(text=f"You got it! The number was {secret_number}.", fg="green")
                # Disable guessing after wwarning
                guess_entry.config(state="disabled")
                guess_button.config(state="disabled")
                
        except ValueError:
            # Handle non_integer input
            message_label.config(text="Invalid input. Please enter a number.", fg="red")
            
    # Clear the entry field for the next game
    guess_entry.delete(0, tk.END)
        
    # Start the first game
    new_game()

        # Run the main event loop
    root.mainloop()  
    # Run the GUI when script is executed
if __name__ == "__main__":
        create_number_guesser()
    
