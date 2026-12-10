import sys
from checkers.piece import King, Piece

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
                        if isinstance(value, King) == True:
                            squares.append('X')
                        else:
                            squares.append('x')

                    elif value.letter == 'o':
                        squares.append(side_border)
                        if isinstance(value, King) == True:
                            squares.append('O')
                        else:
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

    def initialize_pieces(self, player):
        bottom_starting_pos = ['A1', 'C1', 'E1', 'G1', 'B2',
            'D2', 'F2', 'H2', 'A3', 'C3', 'E3', 'G3']
        top_starting_pos = ['B8', 'D8', 'F8', 'H8', 'A7',
            'C7', 'E7', 'G7', 'B6', 'D6', 'F6', 'H6']

        if player.letter == 'x':
            for pos in bottom_starting_pos:
                self.checkerboard[pos] =  Piece('x', pos, 'bottom_to_top')
            for pos in top_starting_pos:
                self.checkerboard[pos] = Piece('o', pos, 'top_to_bottom')
        if player.letter == 'o':
            for pos in bottom_starting_pos:
                self.checkerboard[pos] =  Piece('o', pos, 'bottom_to_top')
            for pos in top_starting_pos:
                self.checkerboard[pos] = Piece('x', pos, 'top_to_bottom')

    def get_active_pieces_ids(self):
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
        open_playable_squares = self.get_open_playable_squares()
        #check to see if new pos is a dark square and whether it is a valid move for the piece
        if (new_position in open_playable_squares) and (new_position in piece.check_moves(self)):
            self.checkerboard[piece.position] = None
            temp.position = new_position
            self.checkerboard[temp.position] = temp
        else:
            return False

    def capture_piece(self, piece, capture_and_landing):
        temp = piece
        opponent_captured, landing = capture_and_landing
        open_playable_squares = self.get_open_playable_squares()

        if landing in open_playable_squares:
            self.checkerboard[piece.position] = None
            self.checkerboard[opponent_captured] = None
            temp.position = landing
            self.checkerboard[temp.position] = temp
        else:
            return False

    def king_rows_squares(self):
        playable_squares = self.get_playable_squares()
        kings_row = []
        for square in playable_squares:
            if square[1] == '1' or square[1] == '8':
                kings_row.append(square)
        return kings_row

    def king_piece(self, piece):
        king_row_squares = self.king_rows_squares()
        if piece.position in king_row_squares:
            piece_number = piece.position[1]
            if (piece_number == '8' and piece.direction == 'bottom_to_top') or (piece_number == '1' and piece.direction == 'top_to_bottom'):
                temp = piece
                self.checkerboard[piece.position] = King(temp.letter, temp.position, 'bidirectional')
            else:
                return False
        else:
            return False
