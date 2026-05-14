import random
import tkinter as tk
from tkinter import messagebox


class GuessingGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title('Number Guessing Game')
        self.root.resizable(False, False)
        self.target_number = None
        self.attempts = 0
        self.create_widgets()
        self.reset_game()

    def create_widgets(self):
        heading = tk.Label(self.root, text='Guess a number between 1 and 100', font=('Arial', 14))
        heading.pack(padx=15, pady=(15, 5))

        self.status_label = tk.Label(self.root, text='Enter your guess below.', font=('Arial', 11))
        self.status_label.pack(padx=15, pady=(0, 10))

        entry_frame = tk.Frame(self.root)
        entry_frame.pack(padx=15, pady=(0, 10))

        self.guess_var = tk.StringVar()
        self.guess_entry = tk.Entry(entry_frame, textvariable=self.guess_var, width=12, font=('Arial', 12))
        self.guess_entry.pack(side=tk.LEFT)
        self.guess_entry.bind('<Return>', lambda event: self.check_guess())

        guess_button = tk.Button(entry_frame, text='Guess', command=self.check_guess, width=10)
        guess_button.pack(side=tk.LEFT, padx=(10, 0))

        self.attempts_label = tk.Label(self.root, text='Attempts: 0', font=('Arial', 11))
        self.attempts_label.pack(padx=15, pady=(0, 15))

        reset_button = tk.Button(self.root, text='Restart Game', command=self.reset_game)
        reset_button.pack(pady=(0, 15))

    def check_guess(self):
        guess_text = self.guess_var.get().strip()
        if not guess_text.isdigit():
            self.status_label.config(text='Please enter a valid number between 1 and 100.')
            return
        guess = int(guess_text)
        if guess < 1 or guess > 100:
            self.status_label.config(text='Number must be between 1 and 100.')
            return

        self.attempts += 1
        self.attempts_label.config(text=f'Attempts: {self.attempts}')

        if guess == self.target_number:
            messagebox.showinfo('Correct!', f'You guessed it in {self.attempts} attempt(s)!')
            self.status_label.config(text='Great job! Click Restart to play again.')
            self.guess_entry.delete(0, tk.END)
            self.guess_entry.config(state='disabled')
        elif guess < self.target_number:
            self.status_label.config(text='Too low. Try a higher number.')
        else:
            self.status_label.config(text='Too high. Try a lower number.')

    def reset_game(self):
        self.target_number = random.randint(1, 100)
        self.attempts = 0
        self.attempts_label.config(text='Attempts: 0')
        self.status_label.config(text='New game started: enter your guess.')
        self.guess_var.set('')
        self.guess_entry.config(state='normal')
        self.guess_entry.focus()


if __name__ == '__main__':
    root = tk.Tk()
    app = GuessingGameApp(root)
    root.mainloop()
