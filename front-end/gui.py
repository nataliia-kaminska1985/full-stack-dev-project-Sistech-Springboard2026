import os
import sys
import tkinter as tk
from tkinter import ttk

# Permette di importare i file dalla cartella back-end
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'back-end'))

from game import Tris
from player import RandomComputerPlayer, SemiGeniusComputerPlayer, GeniusComputerPlayer
from stats import saveStats, loadStats

# Colori dell'interfaccia
BG_COLOR = "#A1ECDA"       # sfondo della finestra
TEXT_COLOR = "#393939"     # testo principale
CELL_COLOR = "#F3EDAE"     # sfondo delle celle
X_COLOR = "#F431B3"        # colore del simbolo X (umano)
O_COLOR = "#0D6C64"        # colore del simbolo O (computer)
BUTTON_COLOR = "#727478"   # bottoni "Nuova partita" e "Fine gioco"
BUTTON_TEXT = "#242323"


class TrisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tris")
        self.root.protocol("WM_DELETE_WINDOW", self.endGame)
        self.root.configure(bg=BG_COLOR, padx=20, pady=20)
        self.game = Tris()
        self.level = tk.StringVar(value="medio")

        # Contatori della sessione di gioco
        self.human_symbol = "X"
        self.computer_symbol = "O"
        self.human_score = 0
        self.computer_score = 0
        self.total_games = 0
        self.current_player = "X"  # di chi e' il turno (modalita' 2 giocatori)
        self.current_level = "medio"  # livello attuale (per salvare le statistiche)

        # --- Frame 1: stato (di chi e' il turno / chi ha vinto) ---
        status_frame = tk.Frame(root, bg=BG_COLOR)
        status_frame.pack(pady=(0, 10))
        self.status = tk.Label(status_frame, text="Tocca a te (X)", font=("Arial", 16, "bold"),
                               bg=BG_COLOR, fg=TEXT_COLOR)
        self.status.pack()

        # --- Frame 2: tabellone con 9 bottoni ---
        board_frame = tk.Frame(root, bg=TEXT_COLOR, padx=2, pady=2)
        board_frame.pack()
        self.buttons = []
        for i in range(9):
            button = tk.Button(board_frame, text=" ", font=("Arial", 32, "bold"), width=3, height=1,
                               bg=CELL_COLOR, relief="flat",
                               command=lambda square=i: self.humanMove(square))
            button.grid(row=i // 3, column=i % 3, padx=2, pady=2)
            self.buttons.append(button)

        # --- Frame 3: scelta del livello ---
        level_frame = tk.Frame(root, bg=BG_COLOR)
        level_frame.pack(pady=10)
        for text, value in [("Facile", "facile"), ("Medio", "medio"),
                    ("Difficile", "difficile"), ("2 giocatori", "2giocatori")]:
            tk.Radiobutton(level_frame, text=text, variable=self.level, value=value,
                           command=self.changeLevel, bg=BG_COLOR, fg=TEXT_COLOR,
                           activebackground=BG_COLOR).pack(side="left", padx=5)

        # --- Frame 4: bottoni "Nuova partita" e "Fine gioco" ---
        controls_frame = tk.Frame(root, bg=BG_COLOR)
        controls_frame.pack(pady=5)
        tk.Button(controls_frame, text="Nuova partita", command=self.reset,
                  bg=BUTTON_COLOR, fg=BUTTON_TEXT, relief="flat", padx=10, pady=5
                  ).pack(side="left", padx=5)
        tk.Button(controls_frame, text="Fine gioco", command=self.endGame,
                  bg=BUTTON_COLOR, fg=BUTTON_TEXT, relief="flat", padx=10, pady=5
                  ).pack(side="left", padx=5)
        tk.Button(controls_frame, text="Statistiche", command=self.showStats,
          bg=BUTTON_COLOR, fg=BUTTON_TEXT, relief="flat", padx=10, pady=5
          ).pack(side="left", padx=5)

        # --- Frame 5: punteggio ---
        score_frame = tk.Frame(root, bg=BG_COLOR)
        score_frame.pack(pady=(10, 0))
        self.score_label = tk.Label(score_frame, text="Tu: 0 | Computer: 0 | Partite: 0",
                                    font=("Arial", 12), bg=BG_COLOR, fg=TEXT_COLOR)
        self.score_label.pack()

    def humanMove(self, square):
        if self.level.get() == "2giocatori":
            self.twoPlayersMove(square)
            return

        if self.game.current_winner or not self.game.makeMove(square, self.human_symbol):
            return  # partita finita o cella occupata
        self.updateBoard()
        if self.checkEnd():
            return
        # Mossa del computer
        if self.level.get() == "facile":
            computer = RandomComputerPlayer(self.computer_symbol)
        elif self.level.get() == "medio":
            computer = SemiGeniusComputerPlayer(self.computer_symbol)
        else:
            computer = GeniusComputerPlayer(self.computer_symbol)

        move = computer.getMove(self.game)
        self.game.makeMove(move, self.computer_symbol)
        self.updateBoard()
        self.checkEnd()

    def twoPlayersMove(self, square):
        if self.game.current_winner or not self.game.makeMove(square, self.current_player):
            return  # partita finita o cella occupata
        self.updateBoard()
        if not self.checkEnd():
            # cambia giocatore: X -> O, O -> X
            self.current_player = "O" if self.current_player == "X" else "X"
            self.status.config(text=f"Tocca a {self.current_player}")

    def updateBoard(self):
        for i in range(9):
            symbol = self.game.board[i]
            color = X_COLOR if symbol == "X" else O_COLOR
            self.buttons[i].config(text=symbol, fg=color)

    def checkEnd(self):
        if self.game.current_winner:
            if self.game.current_winner == self.human_symbol:
                self.human_score += 1
            else:
                self.computer_score += 1
            self.total_games += 1
            self.updateScore()
            self.status.config(text=self.game.current_winner + " ha vinto!")
            return True
        if not self.game.availableMoves():
            self.total_games += 1  # pareggio: la partita conta, ma nessun punto
            self.updateScore()
            self.status.config(text="Pareggio!")
            return True
        self.status.config(text="Tocca a te (X)")
        return False

    def updateScore(self):
        if self.level.get() == "2giocatori":
            text = f"X: {self.human_score} | O: {self.computer_score} | Partite: {self.total_games}"
        else:
            text = f"Tu: {self.human_score} | Computer: {self.computer_score} | Partite: {self.total_games}"
        self.score_label.config(text=text)

    def changeLevel(self):
    # Salva le partite del livello precedente prima di cambiare
        if self.total_games > 0:
            saveStats(self.current_level, self.human_score, self.human_symbol,
                    self.computer_score, self.computer_symbol, self.total_games)
        # Azzera il punteggio per il nuovo livello
        self.human_score = 0
        self.computer_score = 0
        self.total_games = 0
        self.updateScore()
        self.current_level = self.level.get()
        self.reset()


    def reset(self):
        self.game = Tris()
        self.updateBoard()
        self.status.config(text="Tocca a te (X)")
        self.current_player = "X"

    def endGame(self):
        # Salva i punteggi nel file CSV sul Desktop (solo se si e' giocato almeno una partita)
        if self.total_games > 0:
            saveStats(self.level.get(), self.human_score, self.human_symbol,
                      self.computer_score, self.computer_symbol, self.total_games)
        self.root.destroy()  # chiude la finestra


    def showStats(self):
        window = tk.Toplevel(self.root)  # nuova finestra
        window.title("Statistiche")
        columns = ("ID", "Livello", "X", "O", "Pareggi", "Partite", "Data")
        table = ttk.Treeview(window, columns=columns, show="headings")
        for col in columns:
            table.heading(col, text=col)
            table.column(col, width=80, anchor="center")
        table.column("Data", width=150)
        for row in loadStats():
            game_id, mode, h_score, h_sym, c_score, c_sym, draws, total, ts = row
            table.insert("", "end", values=(game_id, mode, h_score, c_score, draws, total, ts))
        # Sessione in corso (non ancora salvata nel file)
        if self.total_games > 0:
            draws = self.total_games - self.human_score - self.computer_score
            table.insert("", "end", values=("in corso", self.level.get(), self.human_score,
                                            self.computer_score, draws, self.total_games, "adesso"))
        table.pack(padx=10, pady=10)

