from player import GeniusComputerPlayer, HumanPlayer, RandomComputerPlayer
from game import Tris
import time

def play(game, x_player, o_player, print_game=True):
    if print_game:
        game.printTrisBoard()  # Stampa il tabellone iniziale
    current_player = x_player  # Inizia il giocatore 'X'
    while game.emptySquares(): # Continua a giocare finché ci sono caselle vuote
        if print_game:
            print(f"Turno di {current_player.symbol}")
        square = current_player.getMove(game)
        if game.makeMove(square, current_player.symbol):
            if print_game:
                print(f"{current_player.symbol} si muove nella casella {square}")
                game.printTrisBoard()
                print('')
                if isinstance(current_player, HumanPlayer):
                    game.printBoard(game.board)
            if game.current_winner:
                if print_game:
                    print(f"{current_player.symbol} vince!")
                return current_player.symbol
            current_player = o_player if current_player == x_player else x_player
        if print_game and isinstance(current_player, RandomComputerPlayer):
            time.sleep(1) # Un breve ritardo per rendere il gioco più leggibile
    if print_game:
        print("È un pareggio!")

if __name__ == '__main__':
    x_player = GeniusComputerPlayer('X')
    o_player = HumanPlayer('O')
    t = Tris()
    play(t, x_player, o_player, print_game=True)