from constants import COORD1, COORD2, DEFAULT_N,DIRS

class OthelloBoard:
    def __init__(self):
        self.board = self.init_board()
        self.default_board()

    def console_board(self):
        HLINE = '    ┌───┬───┬───┬───┬───┬───┬───┬───┐' 
        VLINE = '  {} │ {} │ {} │ {} │ {} │ {} │ {} │ {} │ {} │'

        print('      1   2   3   4   5   6   7   8')
        print(HLINE)
        for y in range(DEFAULT_N):
            print(VLINE.format(chr(9474), *[self.board[x][y] for x in range(DEFAULT_N)]) + f'  {y + 1}')
            if y != DEFAULT_N - 1:
                print('    ├───┼───┼───┼───┼───┼───┼───┼───┤')
        print('    └───┴───┴───┴───┴───┴───┴───┴───┘')

    def default_board(self):
        self.board[COORD1][COORD1] = 'X'
        self.board[COORD1][COORD2] = 'O'
        self.board[COORD2][COORD1] = 'O'
        self.board[COORD2][COORD2] = 'X'

    def init_board(self):
        return [[' '] * DEFAULT_N for i in range(DEFAULT_N)]

    def validate_move(self, token, init_x, init_y):
        if self.board[init_x][init_y] != ' ' or not self.validate_coordinate(init_x, init_y):
            return False

        self.board[init_x][init_y] = token
        sec_token = 'O' if token == 'X' else 'X'
        tokens_to_flip = []

        for x_dir, y_dir in DIRS:
            x, y = init_x, init_y
            x += x_dir
            y += y_dir

            if self.validate_coordinate(x, y) and self.board[x][y] == sec_token:
                x += x_dir
                y += y_dir

                while self.validate_coordinate(x, y) and self.board[x][y] == sec_token:
                    x += x_dir
                    y += y_dir
                if not self.validate_coordinate(x, y):
                    continue

                if self.board[x][y] == token:
                    while True:
                        x -= x_dir
                        y -= y_dir
                        if x == init_x and y == init_y:
                            break
                        tokens_to_flip.append([x, y])

        self.board[init_x][init_y] = ' '
        if len(tokens_to_flip) == 0:
            return False
        return tokens_to_flip

    def validate_coordinate(self, x, y):
        return 0 <= x < DEFAULT_N and 0 <= y < DEFAULT_N

    def avaliable_choices(self, token):
        temp_board = self.board_copy()
        for x, y in self.ret_valid_moves(token):
            temp_board.board[x][y] = '*'
        return temp_board

    def ret_valid_moves(self, token):
        return [[x, y] for x in range(DEFAULT_N) for y in range(DEFAULT_N) if self.validate_move(token, x, y) != False]

    def ret_score(self):
        return {
            'X': sum(row.count('X') for row in self.board),
            'O': sum(row.count('O') for row in self.board)
        }

    def move(self, token, init_x, init_y):
        tokens_to_flip = self.validate_move(token, init_x, init_y)

        if tokens_to_flip == False:
            return False

        self.board[init_x][init_y] = token
        for x, y in tokens_to_flip:
            self.board[x][y] = token
        return True

    def board_copy(self):
        temp_board = OthelloBoard()
        temp_board.board = [row[:] for row in self.board]
        return temp_board

