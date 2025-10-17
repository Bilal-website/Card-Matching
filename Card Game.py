import tkinter as tk
import random

class CardGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Card Game")
        self.root.attributes("-fullscreen", True)
        self.root.bind("<Escape>", lambda e: self.root.attributes("-fullscreen", False))

        # Game state
        self.cards = []
        self.buttons = {}
        self.first_choice = None
        self.lock = False
        self.score = 0
        self.mode = "easy"

        self.main_menu()

    # ---------- Utility to draw background circles ----------
    def draw_background(self):
        canvas = tk.Canvas(self.root, bg="#ffe4e1", highlightthickness=0)
        canvas.pack(fill="both", expand=True)
        colors = ["#ffb6c1", "#add8e6", "#90ee90", "#dda0dd", "#f0e68c"]
        for _ in range(30):
            x, y = random.randint(50, 1300), random.randint(50, 700)
            r = random.randint(30, 80)
            canvas.create_oval(x-r, y-r, x+r, y+r, fill=random.choice(colors), outline="")
        return canvas

    def clear(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    # ---------- MAIN MENU ----------
    def main_menu(self):
        self.clear()
        canvas = self.draw_background()

        title = tk.Label(self.root, text="🎴 Card Game 🎴",
                         font=("Comic Sans MS", 36, "bold"),
                         bg="#ffefd5", fg="#8b0000")
        canvas.create_window(700, 150, window=title)

        play_btn = tk.Button(self.root, text="▶ Play",
                             font=("Arial", 18, "bold"),
                             bg="#32cd32", fg="white",
                             relief="raised", highlightthickness=0,
                             width=14, height=2,
                             activebackground="#228b22",
                             command=self.mode_menu)
        canvas.create_window(700, 350, window=play_btn)

        quit_btn = tk.Button(self.root, text="❌ Quit",
                             font=("Arial", 16, "bold"),
                             bg="#ff4444", fg="white",
                             relief="raised", highlightthickness=0,
                             width=10, height=1,
                             activebackground="#cc0000",
                             command=self.root.quit)
        canvas.create_window(700, 450, window=quit_btn)

    # ---------- MODE MENU ----------
    def mode_menu(self):
        self.clear()
        canvas = self.draw_background()

        title = tk.Label(self.root, text="Select Mode",
                         font=("Comic Sans MS", 28, "bold"),
                         bg="#ffefd5", fg="#006400")
        canvas.create_window(700, 120, window=title)

        easy_btn = tk.Button(self.root, text="😊 Easy",
                             font=("Arial", 16, "bold"),
                             bg="#1e90ff", fg="white",
                             width=15, height=2,
                             activebackground="#104e8b",
                             command=lambda: self.grid_menu("easy"))
        canvas.create_window(700, 250, window=easy_btn)

        hard_btn = tk.Button(self.root, text="🔥 Hard",
                             font=("Arial", 16, "bold"),
                             bg="#ff8c00", fg="black",
                             width=15, height=2,
                             activebackground="#ff4500",
                             command=lambda: self.grid_menu("hard"))
        canvas.create_window(700, 350, window=hard_btn)

    # ---------- GRID MENU ----------
    def grid_menu(self, mode):
        self.mode = mode
        self.clear()
        canvas = self.draw_background()

        title = tk.Label(self.root, text="Choose Grid Size",
                         font=("Comic Sans MS", 28, "bold"),
                         bg="#ffefd5", fg="#800080")
        canvas.create_window(700, 120, window=title)

        g4 = tk.Button(self.root, text="4x4 Grid",
                       font=("Arial", 16, "bold"),
                       bg="#ffa500", fg="black",
                       width=15, height=2,
                       activebackground="#ff8c00",
                       command=lambda: self.start_game(4))
        canvas.create_window(700, 250, window=g4)

        g6 = tk.Button(self.root, text="6x6 Grid",
                       font=("Arial", 16, "bold"),
                       bg="#9932cc", fg="white",
                       width=15, height=2,
                       activebackground="#800080",
                       command=lambda: self.start_game(6))
        canvas.create_window(700, 350, window=g6)

    # ---------- START GAME ----------
    def start_game(self, grid_size):
        self.clear()
        canvas = self.draw_background()
        self.score = 0
        self.first_choice = None
        self.lock = False
        self.buttons = {}

        # Score label
        self.score_label = tk.Label(self.root, text=f"Score: {self.score}",
                                    font=("Arial", 20, "bold"),
                                    bg="#ffefd5", fg="black")
        canvas.create_window(700, 80, window=self.score_label)

        # Board frame
        board_frame = tk.Frame(self.root, bg="#ffe4e1")
        canvas.create_window(700, 380, window=board_frame)

        # Prepare cards
        fruits = ["🍎","🍊","🍉","🍓","🍌","🍒","🍍","🥝",
                  "🍇","🍑","🥥","🥭","🍐","🍋","🍈","🫐",
                  "🍅","🍔","🥕","🥑"]
        needed_pairs = (grid_size * grid_size)//2
        selected = fruits[:needed_pairs]
        self.cards = selected*2
        random.shuffle(self.cards)

        for r in range(grid_size):
            for c in range(grid_size):
                idx = r*grid_size + c
                btn = tk.Button(board_frame, text="❓",
                                font=("Arial", 20, "bold"),
                                width=4, height=2,
                                bg="#add8e6", fg="black",  # default light blue
                                activebackground="#ffcc99",
                                relief="raised", highlightthickness=0,
                                command=lambda i=idx: self.flip(i))
                btn.grid(row=r, column=c, padx=5, pady=5)
                self.buttons[idx] = btn

    # ---------- FLIP LOGIC ----------
    def flip(self, idx):
        btn = self.buttons[idx]
        if self.lock or btn["bg"] == "#90ee90" or btn["text"] != "❓":
            return

        btn.config(text=self.cards[idx], bg="#ffcc99")  # light orange when flipped

        if self.first_choice is None:
            self.first_choice = idx
        else:
            first_idx = self.first_choice
            self.lock = True
            if self.cards[first_idx] == self.cards[idx]:
                # Match
                self.score += 1
                self.buttons[first_idx].config(bg="#90ee90")  # light green
                btn.config(bg="#90ee90")
                self.first_choice = None
                self.lock = False
                if self.check_win():
                    self.show_win()
            else:
                # Wrong
                if self.mode == "hard":
                    self.score -= 1
                self.root.after(800, lambda: self.hide_cards(first_idx, idx))
            self.score_label.config(text=f"Score: {self.score}")

    def hide_cards(self, i, j):
        self.buttons[i].config(text="❓", bg="#add8e6")  # back to light blue
        self.buttons[j].config(text="❓", bg="#add8e6")
        self.first_choice = None
        self.lock = False

    # ---------- WIN CHECK ----------
    def check_win(self):
        for btn in self.buttons.values():
            if btn["bg"] != "#90ee90":
                return False
        return True

    # ---------- WIN POPUP ----------
    def show_win(self):
        self.clear()  # remove game buttons
        canvas = self.draw_background()

           # Win message
        msg = tk.Label(self.root,
                       text=f"🎉 Congratulations! You Won! 🎉\nYour Score: {self.score}",
                       font=("Arial", 24, "bold"),
                       bg="#fffacd", fg="#228b22")
        canvas.create_window(700, 200, window=msg)
    
        # Main Menu button
        menu_btn = tk.Button(self.root, text="🏠 Main Menu",
                             font=("Arial", 16, "bold"),
                             bg="#32cd32", fg="white",
                             width=14, height=2,
                             activebackground="#228b22",
                             command=self.main_menu)
        canvas.create_window(700, 350, window=menu_btn)

# ---------- RUN APP ----------
if __name__ == "__main__":
    root = tk.Tk()
    app = CardGameApp(root)
    root.mainloop()
