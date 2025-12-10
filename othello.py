import time
import random
import sys
from board import OthelloBoard
from constants import DIGITS

class OthelloGame:
    def __init__(self):

        self.board = OthelloBoard()
        self.difficulty = self.set_difficulty()
        self.starter = self.decide_starter()
        self.computer_token, self.player_token = ('X', 'O') if self.starter == 'Computer' else ('O', 'X')

    def set_difficulty(self):
        level = input("how difficult you want to play the game? Enter 1 for easy, 3 for medium, 5 for hard:\n")
        while True:
            if level == '1' or level == '3' or level == '5':
                return int(level)
            level = input(("Invalid Difficulty. Chose a level bewtween 1, 3 and 5:\n"))

    def decide_starter(self):
        return 'Computer' if random.choice(['Computer', 'Player']) == 'Computer' else 'Player'

    def player_move(self):
        digits = DIGITS.split()
        while True:
            print('Enter the coordinates of your move as row and column. For example, "34" means row 3, column 4. Or type "quit" to quit the game:')
            move = input().lower()
            print("\n")
            if move in ('quit'):
                return move
            if len(move) == 2 and move[0] in digits and move[1] in digits:
                x, y = int(move[1]) - 1, int(move[0]) - 1
                if self.board.validate_move(self.player_token, x, y):
                    return [x, y]
            print('Invalid move. Try again and make sure the coordinates are within available moves and also to choose coordinates between 1 and 8.')

    def computer_move(self, depth):
        def minimax(board, depth, alpha, beta, maximizing, token):
            valid_moves = board.ret_valid_moves(token)
            if depth == 0 or not valid_moves:
                return evaluate(board)

            next_token = 'O' if token == 'X' else 'X'

            if maximizing:
                max_eval = float('-inf')
                for move in valid_moves:
                    temp_board = board.board_copy()
                    temp_board.move(token, move[0], move[1])
                    eval = minimax(temp_board, depth - 1, alpha, beta, False, next_token)
                    max_eval = max(max_eval, eval)
                    alpha = max(alpha, eval)
                    if beta <= alpha:
                        break
                return max_eval
            else:
                min_eval = float('inf')
                for move in valid_moves:
                    temp_board = board.board_copy()
                    temp_board.move(token, move[0], move[1])
                    eval = minimax(temp_board, depth - 1, alpha, beta, True, next_token)
                    min_eval = min(min_eval, eval)
                    beta = min(beta, eval)
                    if beta <= alpha:
                        break
                return min_eval

        def evaluate(board):
            return board.ret_score()[self.computer_token]

        possible_moves = self.board.ret_valid_moves(self.computer_token)
        random.shuffle(possible_moves)

        best_move = None
        best_score = float('-inf')
        for move in possible_moves:
            temp_board = self.board.board_copy()
            temp_board.move(self.computer_token, move[0], move[1])
            score = minimax(temp_board, depth, float('-inf'), float('inf'), False, self.player_token)
            if score > best_score:
                best_score = score
                best_move = move
        return best_move

    def print_scores(self):
        scores = self.board.ret_score()
        print(f'\nYour Score: {scores[self.player_token]}\nComputer Score: {scores[self.computer_token]}\n')

    def run(self):

        diff = self.difficulty
        print('\tOthello Board Game!\n')

        while True:

            self.board.default_board()
            self.turn = self.starter
            print(self.turn + ' will start and will take disk X.\n')

            while True:
                if self.turn == 'Player':
                    board = self.board.avaliable_choices(self.player_token)
                    board.console_board()
                    self.print_scores()
                    move = self.player_move()
                    if move == 'quit':
                        print('Quiting...')
                        sys.exit()
                    else:
                        self.board.move(self.player_token, move[0], move[1])
                    if not self.board.ret_valid_moves(self.computer_token):
                        break
                    self.turn = 'Computer'
                else:
                    self.board.console_board()
                    self.print_scores()
                    print('Computer Playing...\n')
                    time.sleep(2)
                    x, y = self.computer_move(diff)
                    self.board.move(self.computer_token, x, y)
                    if not self.board.ret_valid_moves(self.player_token):
                        break
                    self.turn = 'Player'

            self.board.console_board()
            scores = self.board.ret_score()
            print(f'\nX scored: {scores["X"]}\nO scored: {scores["O"]}\n')


            if scores[self.player_token] > scores[self.computer_token]:
                print(f'You won! Final Scores are: {scores[self.player_token] - scores[self.computer_token]}')
                print("Congratulations!")
            elif scores[self.player_token] < scores[self.computer_token]:
                print(f'You lost. Final Scores are: {scores[self.computer_token] - scores[self.player_token]}')
            else:
                print('The game was a tie!')

            sys.exit()

