# ======================================
# CodeAlpha_HangmanGame_UI_by_Shidad
# GUI-based Hangman Game using Tkinter
# ======================================

import tkinter as tk
from tkinter import messagebox
import random

# Predefined words list
WORDS = ["python", "developer", "internship", "programming", "alpha"]

class HangmanGame:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 CodeAlpha Hangman Game by Shidad")
        self.root.geometry("420x470")
        self.root.config(bg="#f2f2f2")

        # Initialize game variables
        self.word = random.choice(WORDS)
        self.guessed = ["_"] * len(self.word)
        self.attempts = 6
        self.used_letters = set()

        # =======================
        # 🔹 Title & Header
        # =======================
        self.header_label = tk.Label(
            root,
            text="🎯 CodeAlpha Hangman Game by Shidad",
            font=("Arial", 18, "bold"),
            bg="#007acc",
            fg="white",
            pady=10
        )
        self.header_label.pack(fill="x")

        # Word display label
        self.word_label = tk.Label(
            root,
            text=" ".join(self.guessed),
            font=("Courier", 26, "bold"),
            bg="#f2f2f2",
            fg="#007acc"
        )
        self.word_label.pack(pady=25)

        # Attempts label
        self.attempts_label = tk.Label(
            root,
            text=f"Attempts left: {self.attempts}",
            font=("Arial", 14, "bold"),
            bg="#f2f2f2",
            fg="#333"
        )
        self.attempts_label.pack(pady=10)

        # Input field
        self.entry = tk.Entry(root, font=("Arial", 18), width=5, justify="center")
        self.entry.pack(pady=10)
        self.entry.focus()

        # Guess button
        self.guess_button = tk.Button(
            root,
            text="Guess",
            command=self.make_guess,
            font=("Arial", 14, "bold"),
            bg="#4CAF50",
            fg="white",
            width=10
        )
        self.guess_button.pack(pady=5)

        # Used letters display
        self.used_label = tk.Label(
            root,
            text="Used letters: None",
            font=("Arial", 12),
            bg="#f2f2f2"
        )
        self.used_label.pack(pady=15)

        # Reset button
        self.reset_button = tk.Button(
            root,
            text="Reset Game",
            command=self.reset_game,
            font=("Arial", 12, "bold"),
            bg="#007acc",
            fg="white",
            width=15
        )
        self.reset_button.pack(pady=10)

        # Footer credit label
        self.footer_label = tk.Label(
            root,
            text="Made with ❤️ by Shidad | CodeAlpha Internship",
            font=("Arial", 10, "italic"),
            bg="#f2f2f2",
            fg="#555"
        )
        self.footer_label.pack(side="bottom", pady=10)

    # =======================
    # 🔹 Game Logic
    # =======================
    def make_guess(self):
        guess = self.entry.get().lower().strip()
        self.entry.delete(0, tk.END)

        if not guess.isalpha() or len(guess) != 1:
            messagebox.showwarning("Invalid Input", "Please enter a single letter.")
            return

        if guess in self.used_letters:
            messagebox.showinfo("Repeated Guess", f"You already guessed '{guess}'.")
            return

        self.used_letters.add(guess)
        self.used_label.config(text=f"Used letters: {', '.join(sorted(self.used_letters))}")

        if guess in self.word:
            for i, letter in enumerate(self.word):
                if letter == guess:
                    self.guessed[i] = guess
            self.word_label.config(text=" ".join(self.guessed))
        else:
            self.attempts -= 1
            self.attempts_label.config(text=f"Attempts left: {self.attempts}")

        # Win / Lose conditions
        if "_" not in self.guessed:
            messagebox.showinfo("🎉 Congratulations!", f"You guessed the word: {self.word}")
            self.disable_game()
        elif self.attempts == 0:
            messagebox.showerror("💀 Game Over", f"You lost! The word was: {self.word}")
            self.disable_game()

    def disable_game(self):
        self.guess_button.config(state="disabled")
        self.entry.config(state="disabled")

    def reset_game(self):
        self.word = random.choice(WORDS)
        self.guessed = ["_"] * len(self.word)
        self.attempts = 6
        self.used_letters.clear()
        self.word_label.config(text=" ".join(self.guessed))
        self.attempts_label.config(text=f"Attempts left: {self.attempts}")
        self.used_label.config(text="Used letters: None")
        self.entry.config(state="normal")
        self.guess_button.config(state="normal")

# =======================
# 🔹 Main App Runner
# =======================
if __name__ == "__main__":
    root = tk.Tk()
    game = HangmanGame(root)
    root.mainloop()
