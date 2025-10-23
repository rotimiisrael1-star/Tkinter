import tkinter as tk
import random

# List of words for the game
WORD_LIST = ['Python', 'Hangman', 'computer', 'programming', 'developer', 'keyword', 'javascript']

class HangmanGame:
    def __init__(self):
        # Initialize the main window
        self.root = tk.Tk()
        self.root.title("Hangman")
        self.root.configure(bg="#f0f0f0")
        self.root.resizable(False, False)

        # Game state variables
        self.chosen_word = ""
        self.guessed_letters = []
        self.incorrect_guess = 0
        self.max_incorrect_guess = 7  # 7 parts: head, body, 2 arms, 2 legs, rope

        # GUI elements
        self.title_label = tk.Label(self.root, text="Hangman Game", font=("Arial", 24, "bold"), bg="#f0f0f0", fg="#333")
        self.title_label.grid(row=0, column=0, columnspan=2, pady=10)

        self.word_display = tk.Label(self.root, text="", font=("Courier", 36, "bold"), bg="#f0f0f0", fg="#007bff")
        self.word_display.grid(row=1, column=0, columnspan=2, pady=10)

        self.guessed_letters_label = tk.Label(self.root, text="Guessed Letters: ", font=("Arial", 14), bg="#f0f0f0", fg="#333")
        self.guessed_letters_label.grid(row=2, column=0, columnspan=2, pady=5)

        self.message_label = tk.Label(self.root, text="Guess a letter:", font=("Arial", 16), bg="#f0f0f0", fg="#333")
        self.message_label.grid(row=3, column=0, pady=5, sticky="e")

        self.guess_entry = tk.Entry(self.root, width=5, font=("Arial", 16))
        self.guess_entry.grid(row=3, column=1, pady=5, sticky="w")

        self.guess_button = tk.Button(self.root, text="Guess", font=("Arial", 14), command=self.handle_guess)
        self.guess_button.grid(row=4, column=0, columnspan=2, pady=10)

        self.hangman_canvas = tk.Canvas(self.root, width=200, height=200, bg="white", highlightthickness=0)
        self.hangman_canvas.grid(row=5, column=0, columnspan=2, pady=10)

        self.new_game_button = tk.Button(self.root, text="New Game", font=("Arial", 14), command=self.new_game)
        self.new_game_button.grid(row=6, column=0, columnspan=2, pady=10)

        # Start the first game
        self.new_game()

    def draw_hangman(self, stage):
        """Draws the Hangman figure based on the number of incorrect guesses."""
        self.hangman_canvas.delete("all")
        # Base and gallows
        self.hangman_canvas.create_line(10, 190, 190, 190, width=3)  # Base
        self.hangman_canvas.create_line(30, 190, 30, 20, width=3)     # Pole
        self.hangman_canvas.create_line(30, 20, 100, 20, width=3)     # Top bar
        self.hangman_canvas.create_line(100, 20, 100, 40, width=3)    # Rope

        # Head
        if stage > 0:
            self.hangman_canvas.create_oval(80, 40, 120, 80, width=3)
        # Body
        if stage > 1:
            self.hangman_canvas.create_line(100, 80, 100, 120, width=3)
        # Left arm
        if stage > 2:
            self.hangman_canvas.create_line(100, 90, 70, 110, width=3)
        # Right arm
        if stage > 3:
            self.hangman_canvas.create_line(100, 90, 130, 110, width=3)
        # Left leg
        if stage > 4:
            self.hangman_canvas.create_line(100, 120, 80, 150, width=3)
        # Right leg
        if stage > 5:
            self.hangman_canvas.create_line(100, 120, 120, 150, width=3)
        # Final noose (for loss)
        if stage > 6:
            self.hangman_canvas.create_line(100, 40, 100, 80, width=3)

    def update_display(self):
        """Updates the word display to show guessed letters and blanks."""
        display_word = ""
        for letter in self.chosen_word:
            if letter in self.guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        self.word_display.config(text=display_word.strip())
        self.guessed_letters_label.config(text="Guessed Letters: " + " ".join(sorted(self.guessed_letters)))
        self.draw_hangman(self.incorrect_guess)

    def handle_guess(self):
        """Processes the user's guess."""
        guess = self.guess_entry.get().lower().strip()
        self.guess_entry.delete(0, tk.END)

        if len(guess) != 1 or not guess.isalpha():
            self.message_label.config(text="Please enter a single letter.", fg="red")
            return

        if guess in self.guessed_letters:
            self.message_label.config(text="You already guessed that letter!", fg="orange")
            return

        self.guessed_letters.append(guess)

        if guess in self.chosen_word:
            self.message_label.config(text="Good guess!", fg="green")
            self.update_display()
            # Check for win condition
            if all(letter in self.guessed_letters for letter in self.chosen_word):
                self.message_label.config(text=f"You win! The word was: {self.chosen_word}", fg="green")
                self.guess_entry.config(state="disabled")
                self.guess_button.config(state="disabled")
        else:
            self.message_label.config(text="Incorrect guess.", fg="red")
            self.incorrect_guess += 1
            self.update_display()
            # Check for loss condition
            if self.incorrect_guess >= self.max_incorrect_guess:
                self.message_label.config(text=f"You lose! The word was: {self.chosen_word}", fg="red")
                self.guess_entry.config(state="disabled")
                self.guess_button.config(state="disabled")

    def new_game(self):
        """Resets the game state and starts a new round."""
        self.chosen_word = random.choice(WORD_LIST).lower()
        self.guessed_letters = []
        self.incorrect_guess = 0
        self.guess_entry.config(state="normal")
        self.guess_button.config(state="normal")
        self.message_label.config(text="Guess a letter:", fg="#333")
        self.update_display()

    def run(self):
        """Runs the main event loop."""
        self.root.mainloop()

if __name__ == "__main__":
    game = HangmanGame()
    game.run()
