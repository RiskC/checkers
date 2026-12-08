class Piece:
    def __init__(self, letter: str, position: str, status: str | None, direction: str | None):
        self.letter =  letter
        self.position = position
        self.status = status
        self.direction = direction

    def __repr__(self) -> str:
        return f'Piece: {self.letter}, {self.position}, {self.status}'


    def squares_delta_distance_away(self, board, delta: int):
        id = self.position

        letter_id = ord(id[0])
        number_id = ord(id[1])

        letter_id_plus_delta = chr(letter_id + delta)
        letter_id_minus_delta = chr(letter_id - delta)

        number_id_plus_delta = chr(number_id + delta)
        number_id_minus_delta = chr(number_id - delta)

        squares_delta_away = []
        if self.direction == 'bottom_to_top':
            squares_delta_away = [letter_id_plus_delta+number_id_plus_delta,
                letter_id_minus_delta+number_id_plus_delta]
        if self.direction == 'top_to_bottom':
            squares_delta_away = [letter_id_plus_delta+number_id_minus_delta,
                letter_id_minus_delta+number_id_minus_delta
            ]

        for square in squares_delta_away:
            if square not in board.checkerboard:
                squares_delta_away.pop(squares_delta_away.index(square))


        return squares_delta_away

    def check_moves(self, board):
        adjacent_squares = self.squares_delta_distance_away(board, 1)
        open_playable_squares = board.open_squares
        res = []
        for pm in adjacent_squares:
            if pm in open_playable_squares:
                res.append(pm)
        return res

    def check_adjacent_opponent(self, board):
        adjacent_squares = self.squares_delta_distance_away(board, 1)
        opponents = []
        for square in adjacent_squares:
            other_piece = board.checkerboard[square]
            if other_piece != None and other_piece.letter != self.letter:
                opponents.append(square)
        return opponents


    def check_captures(self, board):
        adajacent_opponents = self.check_adjacent_opponent(board)
        squares_two_away = self.squares_delta_distance_away(board,2)
        open_squares = board.open_squares

        for square in squares_two_away:
            if square not in open_squares:
                squares_two_away.pop(squares_two_away.index(square))

        potential_captures = list(zip(adajacent_opponents,squares_two_away))

        return potential_captures


class King(Piece):
    def __init(self, letter, position, status, direction):
        super().__init__(letter, position, 'King', direction)
