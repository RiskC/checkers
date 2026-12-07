class Piece:
    def __init__(self, letter: str, position: str, status: str | None, direction: str | None):
        self.letter =  letter
        self.position = position
        self.status = status
        self.direction = direction

    def __repr__(self) -> str:
        return f'Piece: {self.letter}, {self.position}, {self.status}'

    def check_moves(self, board):
        open_playable_squares = board.get_open_playable_squares()
            # need to determine adjacent squares
            # add +1 or more to digit of id since we are heading bottom to top
            # add and subtract 1 or more to letter id since we are heading bottom to top
            # i = letter, j = digit
        id = self.position

        letter_id = ord(id[0])
        number_id = ord(id[1])

        letter_id_plus_one = chr(letter_id + 1)
        letter_id_minus_one = chr(letter_id - 1)

        number_id_plus_one = chr(number_id + 1)
        number_id_minus_one = chr(number_id - 1)

        potential_moves = []
        if self.direction == 'bottom_to_top':
            potential_moves = [letter_id_minus_one+number_id_plus_one,
                letter_id_plus_one+number_id_plus_one]

        if self.direction == 'top_to_bottom':
            potential_moves = [letter_id_minus_one+number_id_minus_one,
                letter_id_plus_one+number_id_minus_one]

        res = []
        for pm in potential_moves:
            if pm in open_playable_squares:
                res.append(pm)
        return res


    def move(self):
        pass

    def jump(self):
        pass



class King(Piece):
    def __init(self, letter, position, status):
        self.letter = None
        self.position = None
        self.status = King



    def move(self):
        pass

    def jump(self):
        pass
