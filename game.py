from player import HumanPlayer


class Tris():
    def __init__(self):
        self.board = self.makeBoard()  # Crea un nuovo tabellone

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

    def availableMoves(self):
        # Restituisce una lista di indici delle celle vuote
        moves = []
        for (i, square) in enumerate(self.board):
            if square == ' ':
                moves.append(i)
        return moves

if __name__ == "__main__":
    newGame = Tris()
    newGame.printBoard(newGame.board)
    print("Available moves:", newGame.availableMoves())

    # 1. Initialize game and players
    player_x = HumanPlayer('X')

    player_o = HumanPlayer('O')

    # 2. Print initial board
    print("--- Initial Board ---")
    newGame.printBoard(newGame.board)
    print("Available moves:", newGame.availableMoves())
    
    # 3. Simulate a move
    print("\n--- Making a move ---")
    newGame.board[4] = player_x.symbol 
    newGame.printBoard(newGame.board)
    print("Available moves after move:", newGame.availableMoves())


