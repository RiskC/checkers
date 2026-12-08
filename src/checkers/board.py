import sys
from checkers.piece import Piece

class Board:
    def __init__(self):
        self.checkerboard = self.board_grid()


    def __repr__(self) -> str:
        return f'{Board}'

    def board_grid(self):

        column_n:int = 8
        row_n: int = 8
        board_grid:dict = {}

        #nested loop to create the board dictionary
        for i in range(row_n):
            for j in range(column_n):
                id = chr(ord('A')+i) + f'{j+1}'
                board_grid[id] = None
        return board_grid


    def print_board(self):
        squares: list = []
        letters_x_axis = "   a b c d e f g h"
        top_border: str = "   _______________ "
        bottom_border: str = "   ⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺ "
        side_border: str = "|"
        square = "|_"

        # i is digit, j is letter for board_keys ids

        for i in range(8,0,-1):
            squares.append(str(i))
            squares.append(" ")
            for j in range(8):
                id = chr(ord('A')+j) + f'{i}'
                if self.checkerboard[id] != None:
                    value = self.checkerboard[id]

                    # look up what the piece holds and print it
                    if value.letter == 'x':
                        squares.append(side_border)
                        squares.append('x')

                    elif value.letter == 'o':
                        squares.append(side_border)
                        squares.append('o')

                elif self.checkerboard[id] == None and i == 1:
                    squares.append(side_border)
                    squares.append(" ")
                else:
                    squares.append(square)

            if i != 1:
                squares.append(side_border)
                squares.append("\n")


            else:
                squares.append(side_border)

        return f'{top_border}\n{"".join(squares)}\n{bottom_border}\n{letters_x_axis}'


    def get_active_pieces(self):
        active_pieces = []
        for key in self.checkerboard:
            if self.checkerboard[key] != None:
                active_pieces.append(key)
        return active_pieces


    def reset_board(self):
        self.checkerboard = self.board_grid()
        return self.print_board()


    def get_square_contents(self, id)-> Piece | str:
        if id in self.checkerboard:
            return self.checkerboard[id]
        else:
            return 'invalid square ID'


    def is_square_empty(self, id):
        if id in self.checkerboard:
            return self.checkerboard[id] == None


    def initialize_pieces(self, player):
        bottom_starting_pos = ['A1', 'C1', 'E1', 'G1', 'B2',
            'D2', 'F2', 'H2', 'A3', 'C3', 'E3', 'G3']
        top_starting_pos = ['B8', 'D8', 'F8', 'H8', 'A7',
            'C7', 'E7', 'G7', 'B6', 'D6', 'F6', 'H6']

        if player.letter == 'x':
            for pos in bottom_starting_pos:
                self.checkerboard[pos] =  Piece('x', pos, 'man', 'bottom_to_top')
            for pos in top_starting_pos:
                self.checkerboard[pos] = Piece('o', pos, 'man', 'top_to_bottom')
        if player.letter == 'o':
            for pos in bottom_starting_pos:
                self.checkerboard[pos] =  Piece('o', pos, 'man', 'bottom_to_top')
            for pos in top_starting_pos:
                self.checkerboard[pos] = Piece('x', pos, 'man', 'top_to_bottom')

    def get_playable_squares(self):
        playable_squares = []
        #i for digit, j for letter
        # first loop is for even, second is for odd
        for i in range(8,0,-2):
            for j in range(1,8,2):
                id = chr(ord('A')+j) + f'{i}'
                playable_squares.append(id)
        for i in range(7,0,-2):
            for j in range(0,7,2):
                id = chr(ord('A')+j) + f'{i}'
                playable_squares.append(id)
        return playable_squares

    def get_open_playable_squares(self):
        open_playable_squares = []
        for square in self.get_playable_squares():
            if self.is_square_empty(square) == True:
                open_playable_squares.append(square)
        return open_playable_squares

    def move_piece(self, piece, new_position):
        temp = piece

        if new_position in self.get_open_playable_squares() and (new_position in piece.check_moves(self)):
            self.checkerboard[piece.position] = None
            temp.position = new_position
            self.checkerboard[temp.position] = temp
        else:
            return 'square is either invalid or an opponent piece is there'

    def capture_piece(self, piece, new_position):
        temp = piece
        captured_and_landings = piece.check_captures(self)

        for cl in captured_and_landings:
            if new_position == cl[1]:
                res = cl
                self.checkerboard[piece.position] = None
                self.checkerboard[res[0]] = None
                temp.position = res[1]
                self.checkerboard[temp.position] = temp
                break
            else:
                print('whoops something broke! sorry')
                print('insert more credits')
                sys.exit(1)
