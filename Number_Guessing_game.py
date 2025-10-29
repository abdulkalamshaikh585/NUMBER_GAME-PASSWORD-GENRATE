import tkinter as tk
from tkinter import messagebox
import random

class NumberGuessingGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Mr_ABDUL – Number Guessing Game 🚆")
        self.root.geometry("800x600")   # Bigger game window
        self.root.config(bg="#101820")  # Dark railway theme
        self.root.resizable(False, False)

        # Game state
        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0

        # --- Canvas for Train Animation ---
        self.canvas = tk.Canvas(root, width=800, height=250, bg="#2d3436", highlightthickness=0)
        self.canvas.pack()

        # Railway track
        self.canvas.create_rectangle(0, 200, 800, 250, fill="gray25")
        for i in range(0, 800, 40):
            self.canvas.create_rectangle(i, 220, i+20, 230, fill="white")

        # Train body (rectangle coaches)
        self.train = []
        for i in range(3):  # 3 coaches
            coach = self.canvas.create_rectangle(50 + i*120, 150, 150 + i*120, 200, fill="firebrick1")
            wheel1 = self.canvas.create_oval(60 + i*120, 195, 80 + i*120, 215, fill="black")
            wheel2 = self.canvas.create_oval(120 + i*120, 195, 140 + i*120, 215, fill="black")
            self.train.append(coach)
            self.train.append(wheel1)
            self.train.append(wheel2)

        # Railway Signal
        self.signal_post = self.canvas.create_rectangle(700, 50, 720, 200, fill="gray40")
        self.signal_light = self.canvas.create_oval(690, 20, 730, 60, fill="red")  # starts red
        self.signal_state = "red"
        self.animate_signal()

        # Animate train
        self.animate_train()

        # --- Game UI ---
        self.title_label = tk.Label(
            root, text="🚆 Mr_ABDUL – Number Guessing Game 🎯", 
            font=("Comic Sans MS", 20, "bold"),
            fg="white", bg="#101820"
        )
        self.title_label.pack(pady=10)

        self.instruction = tk.Label(
            root, text="I picked a number between 1 and 100.\nCan you guess it?",
            font=("Arial", 14), fg="#f5f5f5", bg="#101820"
        )
        self.instruction.pack(pady=10)

        self.entry = tk.Entry(root, font=("Arial", 16), justify="center", width=10)
        self.entry.pack(pady=10, ipady=5)

        self.btn = tk.Button(
            root, text="🔥 Guess", font=("Arial", 14, "bold"),
            bg="#4caf50", fg="white", activebackground="#45a049",
            width=15, command=self.check_guess
        )
        self.btn.pack(pady=10)

        self.feedback = tk.Label(
            root, text="", font=("Arial", 14, "bold"),
            fg="yellow", bg="#101820"
        )
        self.feedback.pack(pady=15)

        self.attempts_label = tk.Label(
            root, text="Attempts: 0", font=("Arial", 12, "bold"),
            fg="white", bg="#101820"
        )
        self.attempts_label.pack(pady=5)

        self.restart_btn = tk.Button(
            root, text="🔄 Restart Game", font=("Arial", 12, "bold"),
            bg="#2196f3", fg="white", activebackground="#1976d2",
            width=18, command=self.restart_game
        )
        self.restart_btn.pack(pady=15)

    def animate_train(self):
        """Move train across screen"""
        for part in self.train:
            self.canvas.move(part, 5, 0)

        # Get position of first coach
        x1, _, x2, _ = self.canvas.coords(self.train[0])
        if x2 > 800:  # Reset train when it goes out of frame
            for part in self.train:
                self.canvas.move(part, -800, 0)

        self.root.after(100, self.animate_train)

    def animate_signal(self):
        """Change railway signal color"""
        if self.signal_state == "red":
            self.canvas.itemconfig(self.signal_light, fill="green")
            self.signal_state = "green"
        else:
            self.canvas.itemconfig(self.signal_light, fill="red")
            self.signal_state = "red"

        self.root.after(2000, self.animate_signal)  # switch every 2 sec

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1
            self.attempts_label.config(text=f"Attempts: {self.attempts}")

            if guess < self.number_to_guess:
                self.feedback.config(text="📉 Too low! Try again.", fg="skyblue")
            elif guess > self.number_to_guess:
                self.feedback.config(text="📈 Too high! Try again.", fg="tomato")
            else:
                messagebox.showinfo(
                    "🎉 You Win!",
                    f"Correct! 🎯 The number was {self.number_to_guess}\nAttempts: {self.attempts}"
                )
                self.restart_game()
        except ValueError:
            self.feedback.config(text="❌ Please enter a valid number.", fg="orange")

    def restart_game(self):
        self.number_to_guess = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, tk.END)
        self.feedback.config(text="")
        self.attempts_label.config(text="Attempts: 0")

# Run the game
if __name__ == "__main__":
    root = tk.Tk()
    app = NumberGuessingGame(root)
    root.mainloop()
