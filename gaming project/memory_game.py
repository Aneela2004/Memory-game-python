import tkinter as tk
import random
import time

class MemoryGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Memory Card Matching Game")

        self.menu_screen()

    # -----------------------------------------------------
    # MENU SCREEN
    # -----------------------------------------------------
    def menu_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="Memory Card Game", font=("Arial", 24)).pack(pady=20)

        tk.Button(self.root, text="Start Game", font=("Arial", 16),
                  command=self.difficulty_screen).pack(pady=10)

        tk.Button(self.root, text="How to Play", font=("Arial", 16),
                  command=self.instructions_screen).pack(pady=10)

        tk.Button(self.root, text="Quit", font=("Arial", 16),
                  command=self.root.quit).pack(pady=10)

    # -----------------------------------------------------
    # INSTRUCTIONS SCREEN
    # -----------------------------------------------------
    def instructions_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        text = (
            "Instructions:\n\n"
            "1. Select a difficulty level.\n"
            "2. All cards will be shown for 2 seconds as a hint.\n"
            "3. Cards flip back, and the game starts.\n"
            "4. Match all card pairs to win.\n"
        )

        tk.Label(self.root, text=text, font=("Arial", 14)).pack(pady=20)
        tk.Button(self.root, text="Back", font=("Arial", 14),
                  command=self.menu_screen).pack(pady=20)

    # -----------------------------------------------------
    # DIFFICULTY SCREEN
    # -----------------------------------------------------
    def difficulty_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="Choose Difficulty", font=("Arial", 22)).pack(pady=20)

        tk.Button(self.root, text="Easy (4x4)", font=("Arial", 16),
                  command=lambda: self.start_game(4)).pack(pady=10)

        tk.Button(self.root, text="Medium (6x6)", font=("Arial", 16),
                  command=lambda: self.start_game(6)).pack(pady=10)

        tk.Button(self.root, text="Hard (8x8)", font=("Arial", 16),
                  command=lambda: self.start_game(8)).pack(pady=10)

        tk.Button(self.root, text="Back", font=("Arial", 16),
                  command=self.menu_screen).pack(pady=20)

    # -----------------------------------------------------
    # START GAME
    # -----------------------------------------------------
    def start_game(self, size):
        for widget in self.root.winfo_children():
            widget.destroy()

        self.size = size
        total_cards = size * size
        pairs = total_cards // 2

        # generate emojis for the board
        base_emojis = ["🍎", "🍌", "🍇", "🍒", "🥝", "🍑", "🍉", "🍍", "🌶️", "🍋",
                       "🫐", "🍏", "🥥", "🍈", "🍓", "🥭", "🍐", "🍔", "🍕", "🍪",
                       "🌽", "🥕", "🥔", "🥦", "🍄", "🌰", "🥜", "🍿", "🍩", "🍫"]

        emojis = base_emojis[:pairs] * 2
        random.shuffle(emojis)

        self.values = emojis
        self.buttons = []
        self.first = None
        self.second = None
        self.matched = []

        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack(pady=20)

        for i in range(size):
            for j in range(size):
                index = i * size + j
                btn = tk.Button(self.board_frame, text="?", width=6, height=3,
                                font=("Arial", 18), bg="#ADD8E6",
                                command=lambda idx=index: self.on_click(idx))
                btn.grid(row=i, column=j, padx=5, pady=5)
                self.buttons.append(btn)

        # show hint for 2 seconds
        self.show_hint()

    # -----------------------------------------------------
    # HINT FEATURE
    # -----------------------------------------------------
    def show_hint(self):
        for i, btn in enumerate(self.buttons):
            btn.config(text=self.values[i], state="disabled", bg="#90EE90")

        self.root.after(2000, self.start_game_after_hint)

    def start_game_after_hint(self):
        for btn in self.buttons:
            btn.config(text="?", state="normal", bg="#ADD8E6")

    # -----------------------------------------------------
    # GAME CLICK HANDLER
    # -----------------------------------------------------
    def on_click(self, index):
        if index in self.matched:
            return

        btn = self.buttons[index]
        btn.config(text=self.values[index], state="disabled", bg="#90EE90")

        if self.first is None:
            self.first = index
        elif self.second is None:
            self.second = index
            self.root.after(500, self.check_match)

    # -----------------------------------------------------
    # MATCH CHECK
    # -----------------------------------------------------
    def check_match(self):
        if self.values[self.first] == self.values[self.second]:
            self.matched.append(self.first)
            self.matched.append(self.second)
        else:
            self.buttons[self.first].config(text="?", state="normal", bg="#ADD8E6")
            self.buttons[self.second].config(text="?", state="normal", bg="#ADD8E6")

        self.first = None
        self.second = None

        if len(self.matched) == len(self.values):
            self.win_screen()

    # -----------------------------------------------------
    # WIN SCREEN
    # -----------------------------------------------------
    def win_screen(self):
        for widget in self.root.winfo_children():
            widget.destroy()

        tk.Label(self.root, text="You Won!", font=("Arial", 30), fg="green").pack(pady=20)

        tk.Button(self.root, text="Play Again", font=("Arial", 16),
                  command=self.difficulty_screen).pack(pady=10)

        tk.Button(self.root, text="Main Menu", font=("Arial", 16),
                  command=self.menu_screen).pack(pady=10)

        tk.Button(self.root, text="Quit", font=("Arial", 16),
                  command=self.root.quit).pack(pady=10)


root = tk.Tk()
root.geometry("600x700")
game = MemoryGame(root)
root.mainloop()
