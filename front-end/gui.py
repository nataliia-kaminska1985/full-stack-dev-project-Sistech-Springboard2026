import os
import sys
import tkinter as tk

# Permette di importare i file dalla cartella back-end
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'back-end'))

from game import Tris
from player import RandomComputerPlayer, SemiGeniusComputerPlayer, GeniusComputerPlayer


class TrisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tris")
        self.game = Tris()
        self.level = tk.StringVar(value="medio")

        # Testo in alto: di chi e' il turno / chi ha vinto
        self.status = tk.Label(root, text="Tocca a te (X)", font=("Arial", 16))
        self.status.grid(row=0, column=0, columnspan=3, pady=10)

        # 9 bottoni = 9 celle
        self.buttons = []
        for i in range(9):
            button = tk.Button(root, text=" ", font=("Arial", 32), width=3, height=1,
                               command=lambda square=i: self.humanMove(square))
            button.grid(row=i // 3 + 1, column=i % 3)
            self.buttons.append(button)

        # Bottone per ricominciare
        tk.Button(root, text="Nuova partita", command=self.reset).grid(
            row=4, column=0, columnspan=3, pady=10)
                # Scelta del livello
        tk.Radiobutton(root, text="Facile", variable=self.level, value="facile",
                       command=self.reset).grid(row=5, column=0)
        tk.Radiobutton(root, text="Medio", variable=self.level, value="medio",
                       command=self.reset).grid(row=5, column=1)
        tk.Radiobutton(root, text="Difficile", variable=self.level, value="difficile",
                       command=self.reset).grid(row=5, column=2)

    def humanMove(self, square):
        if self.game.current_winner or not self.game.makeMove(square, "X"):
            return  # partita finita o cella occupata
        self.updateBoard()
        if self.checkEnd():
            return
        # Mossa del computer
        if self.level.get() == "facile":
            computer = RandomComputerPlayer("O")
        elif self.level.get() == "medio":
            computer = SemiGeniusComputerPlayer("O")
        else:
            computer = GeniusComputerPlayer("O")

        move = computer.getMove(self.game)
        move = computer.getMove(self.game)
        self.game.makeMove(move, "O")
        self.updateBoard()
        self.checkEnd()

    def updateBoard(self):
        for i in range(9):
            self.buttons[i].config(text=self.game.board[i])

    def checkEnd(self):
        if self.game.current_winner:
            self.status.config(text=self.game.current_winner + " ha vinto!")
            return True
        if not self.game.availableMoves():
            self.status.config(text="Pareggio!")
            return True
        self.status.config(text="Tocca a te (X)")
        return False

    def reset(self):
        self.game = Tris()
        self.updateBoard()
        self.status.config(text="Tocca a te (X)")


if __name__ == "__main__":
    root = tk.Tk()
    TrisGUI(root)
    root.mainloop()
