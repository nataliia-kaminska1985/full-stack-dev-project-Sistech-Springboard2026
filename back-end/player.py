import random

class Player():
    def __init__(self, symbol):
        self.symbol = symbol

    def getMove(self, game):
        pass  # This method will be overridden in subclasses

class HumanPlayer(Player):
    def __init__(self, symbol):
        super().__init__(symbol)

    def getMove(self, game):
        #se vogliamo inserire il nostro simbolo la cella deve essere VALIDA, ovvero vuota e non occupata da un altro simbolo

        valid_square = False
        value = None

        while not valid_square:
            square = input(self.symbol + " è il tuo turno! Scegli una cella (0-8): ")
            try:
                value = int(square)
                if value not in game.availableMoves():
                    raise ValueError
                valid_square = True
            except ValueError:
                print("Cella non valida. Prova di nuovo!")

        return value

class RandomComputerPlayer(Player):
    def __init__(self, symbol):
        super().__init__(symbol)

    def getMove(self, game):
        square = random.choice(game.availableMoves())
        return square
