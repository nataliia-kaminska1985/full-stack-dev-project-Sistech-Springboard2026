from player import HumanPlayer, RandomComputerPlayer


class Tris():
    def __init__(self):
        self.board = self.makeBoard()  # Crea un nuovo tabellone
        self.current_winner = None  # Tiene traccia del vincitore


    @staticmethod
    def makeBoard():
        # Crea un tabellone vuoto con 9 celle
        return [' ' for _ in range(9)]

    @staticmethod
    def printBoard(board):
        # Stampa il tabellone in un formato leggibile
        # 0 | 1 | 2
        # 3 | 4 | 5
        # 6 | 7 | 8

        # col (j) 0 | col (j) 1 | col (j) 2
        # 0,0 | 0,1 | 0,2 riga(i) 0
        # 1,0 | 1,1 | 1,2 riga(i) 1
        # 2,0 | 2,1 | 2,2 riga(i) 2

        numberBoard = [[str(i) for i in range(j * 3, (j + 1) * 3)] for j in range(3)]
        for row in numberBoard:
            print('| ' + ' | '.join(row) + ' |')

    def printTrisBoard(self):
        # Stampa il tabellone con i simboli dei giocatori
        for row in [self.board[i * 3:(i + 1) * 3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    def availableMoves(self):
        # Restituisce una lista di indici delle celle vuote
        moves = []
        for (i, square) in enumerate(self.board):
            if square == ' ':
                moves.append(i)
        return moves

    # Funzioni di utilità per il gioco
    def emptySquares(self):
        # Restituisce True se ci sono celle vuote, altrimenti False
        return ' ' in self.board

    def numEmptySquares(self):
        # Restituisce il numero di celle vuote
        return self.board.count(' ')

    def makeMove(self, square, symbol):
        # Se la cella è vuota, inserisce il simbolo del giocatore e restituisce True
        if self.board[square] == ' ':
            self.board[square] = symbol
            if self.win(square, symbol):
                self.current_winner = symbol
            return True
        return False

    def win(self, square, symbol):
        # Controlla se il giocatore ha vinto dopo aver fatto la mossa
        # Nel Tris vincere significa avere 3 simboli uguali in una riga, colonna o diagonale

        # Controllo riga
        row_ind = square // 3  # Determina la riga della cella
        row = self.board[row_ind * 3:(row_ind + 1) * 3] #esempio row_id = 2 -> [6, 7, 8]
        if all([s == symbol for s in row]):
            return True

        # Controllo colonna
        col_ind = square % 3  # Determina la colonna della cella
        column = [self.board[col_ind + i * 3] for i in range(3)] #esempio col_ind = 1 -> [1, 4, 7]
        if all([s == symbol for s in column]):
            return True

        # Controllo diagonale
        if square % 2 == 0:  # Solo le celle pari possono essere parte di una diagonale
            diagonal1 = [self.board[i] for i in [0, 4, 8]]  # Diagonale principale
            if all([s == symbol for s in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]  # Diagonale secondaria
            if all([s == symbol for s in diagonal2]):
                return True

        return False  # Nessuna condizione di vittoria soddisfatta
    
if __name__ == "__main__":
    newGame = Tris()
    human = HumanPlayer("X")
    computer = RandomComputerPlayer("O")

    newGame.printBoard(newGame.board)
    print("Available moves:", newGame.availableMoves())

    #Mossa del giocatore
    move = human.getMove(newGame)
    newGame.board[move] = human.symbol

    #mossa del compuyer
    move = computer.getMove(newGame)
    newGame.board[move] = computer.symbol
    print("Il computer ha scelto:", move)

    print("Board:", newGame.board)
    print("Avialable moves:", newGame.availableMoves())
