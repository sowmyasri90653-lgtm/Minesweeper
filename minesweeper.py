import tkinter as tk
from tkinter import messagebox
import random

# Game configuration
GRID_SIZE = 8  # 8x8 grid
MINES_COUNT = 10
CELL_SIZE = 40

class Minesweeper:
    def __init__(self, root):
        self.root = root
        self.root.title("Minesweeper")
        self.buttons = {}
        self.mines = set(random.sample(range(GRID_SIZE*GRID_SIZE), MINES_COUNT))
        self.revealed = set()
        self.create_buttons()

    def create_buttons(self):
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                btn = tk.Button(self.root, width=4, height=2,
                                command=lambda r=row, c=col: self.reveal_cell(r, c))
                btn.bind("<Button-3>", lambda e, r=row, c=col: self.flag_cell(r, c))
                btn.grid(row=row, column=col)
                self.buttons[(row, col)] = btn

    def reveal_cell(self, row, col):
        idx = row * GRID_SIZE + col
        btn = self.buttons[(row, col)]
        if idx in self.mines:
            btn.config(text="💣", bg="red")
            self.game_over()
        else:
            count = self.count_mines_around(row, col)
            btn.config(text=str(count) if count > 0 else "", bg="lightgrey", relief=tk.SUNKEN)
            self.revealed.add((row, col))
            if count == 0:
                # reveal neighbors
                for r in range(max(0,row-1), min(GRID_SIZE,row+2)):
                    for c in range(max(0,col-1), min(GRID_SIZE,col+2)):
                        if (r,c) not in self.revealed:
                            self.reveal_cell(r,c)
            if self.check_win():
                messagebox.showinfo("Minesweeper", "Congratulations! You won!")
                self.root.quit()

    def flag_cell(self, row, col):
        btn = self.buttons[(row, col)]
        if btn["text"] == "🚩":
            btn.config(text="")
        elif btn["text"] == "":
            btn.config(text="🚩")

    def count_mines_around(self, row, col):
        count = 0
        for r in range(max(0,row-1), min(GRID_SIZE,row+2)):
            for c in range(max(0,col-1), min(GRID_SIZE,col+2)):
                if (r*GRID_SIZE + c) in self.mines:
                    count += 1
        return count

    def game_over(self):
        for (r,c) in self.mines:
            self.buttons[(r,c)].config(text="💣", bg="red")
        messagebox.showerror("Minesweeper", "Game Over! You hit a mine.")
        self.root.quit()

    def check_win(self):
        return len(self.revealed) == GRID_SIZE*GRID_SIZE - MINES_COUNT

if __name__ == "__main__":
    root = tk.Tk()
    game = Minesweeper(root)
    root.mainloop()
