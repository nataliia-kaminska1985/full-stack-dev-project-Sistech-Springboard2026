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

class GeniusComputerPlayer(Player):
    def __init__(self, symbol):
        super().__init__(symbol)

    def getMove(self, game):
        if len(game.availableMoves()) == 9:
            square = random.choice(game.availableMoves())  # Randomly choose a corner or center
        else:
            square = self.minimax(game, self.symbol)['position']
        return square

    def minimax(self, state, player):
        #inizializzare un max_player (vogliamo massimizzare il num di vittorie: dev e vincere)
        #inizializzare un min_player (vogliamo minimizzare il num di vittorie: deve perdere)
        max_player = self.symbol  # Yourself!
        min_player = 'O' if player == 'X' else 'X'

        # Step 1: gestione casi Base

        # Check if the previous move is a winner
        if state.current_winner == min_player:
            return {'position': None, 'score': 1 * (state.numEmptySquares() + 1) if min_player == max_player else -1 * (state.numEmptySquares() + 1)}

        elif not state.emptySquares():
            return {'position': None, 'score': 0}

        if player == max_player:
            best = {'position': None, 'score': -float('inf')}
        else:
            best = {'position': None, 'score': float('inf')}

        # Step 2: Logica ricorsiva: simulare tutte le mosse possibili e scegliere la migliore

        for possible_move in state.availableMoves():
            # 1. Simula la mossa
            state.makeMove(possible_move, player)

            # 2. Ricorsione per calcolare lo score
            sim_score = self.minimax(state, min_player)

            # 3. "Annulla" la mossa per esplorare altre possibilità
            state.board[possible_move] = ' '
            state.current_winner = None
            sim_score['position'] = possible_move

            # 4. Aggiorna il "miglior punteggio"
            if player == max_player:
                if sim_score['score'] > best['score']:
                    best = sim_score
            else:
                if sim_score['score'] < best['score']:
                    best = sim_score

        return best

class SemiGeniusComputerPlayer(Player): #TO DO: implementare una strategia più intelligente per il giocatore semi-genio ma che faccia ancora errori, ad esempio scegliendo mosse casuali ma con una probabilità di fare la mossa migliore
    def __init__(self, symbol):
        super().__init__(symbol)

    def getMove(self, game):
        # Implement a simple strategy for the semi-genius player
        # For example, choose a random available move
        square = random.choice(game.availableMoves())
        return square

class SemiGeniusComputerPlayer(Player):
    def __init__(self, symbol):
        super().__init__(symbol)

    def getMove(self, game):
        opponent = 'O' if self.symbol == 'X' else 'X'

        # 1. Se posso vincere con una mossa, la faccio
        for square in game.availableMoves():
            if self.isWinningMove(game, square, self.symbol):
                return square

        # 2. Se l'avversario puo' vincere, lo blocco
        for square in game.availableMoves():
            if self.isWinningMove(game, square, opponent):
                return square

        # 3. Altrimenti: centro se libero, poi mossa casuale
        if 4 in game.availableMoves():
            return 4
        return random.choice(game.availableMoves())

    def isWinningMove(self, game, square, symbol):
        # Prova la mossa, controlla la vittoria, poi la annulla
        game.board[square] = symbol
        result = game.win(square, symbol)
        game.board[square] = ' '
        return result
