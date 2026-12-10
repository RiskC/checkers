class Piece:
    def __init__(self, letter: str, position: str, direction: str | None):
        self.letter =  letter
        self.position = position
        self.direction = direction

    def __repr__(self) -> str:
        return f'Piece: {self.letter}, {self.position}, {self.direction}'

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
        if self.direction == 'bidirectional':
            squares_delta_away = [
                letter_id_plus_delta+number_id_plus_delta,
                letter_id_plus_delta+number_id_minus_delta,
                letter_id_minus_delta+number_id_minus_delta,
                letter_id_minus_delta+number_id_plus_delta
            ]

        res = []
        for square in squares_delta_away:
            if square in board.checkerboard:
                res.append(square)

        return res

    def check_moves(self, board):
        adjacent_squares = self.squares_delta_distance_away(board, 1)
        open_playable_squares = board.get_open_playable_squares()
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
        squares_one_away = self.squares_delta_distance_away(board,1)
        adjacent_opponents = self.check_adjacent_opponent(board)
        playable_squares = board.get_playable_squares()
        open_squares = board.get_open_playable_squares()

        origin_id = self.position
        captured_and_landings = []
        for square in squares_one_away:
            if square in adjacent_opponents and square in playable_squares:
                letter_origin_offset = ord(square[0]) - ord(origin_id[0])
                number_origin_offset = ord(square[1]) - ord(origin_id[1])

                landing_letter = chr(ord(origin_id[0]) + letter_origin_offset * 2)
                landing_number = chr(ord(origin_id[1]) + number_origin_offset * 2)
                landing = landing_letter+landing_number

                if landing in open_squares:
                    con = (square, landing)
                    captured_and_landings.append(con)

        return captured_and_landings

class King(Piece):
    def __init__(self, letter, position, direction):
        super().__init__(letter, position, direction)


    def squares_delta_distance_away(self, board, delta: int):
        return super().squares_delta_distance_away(board, delta)

    def check_moves(self, board):
        return super().check_moves(board)

    def check_adjacent_opponent(self, board):
        return super().check_adjacent_opponent(board)

    def check_captures(self, board):
        return super().check_captures(board)
