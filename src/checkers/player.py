import random

class Player:
    def __init__(self, letter, piece_count: int | None, king_count: int| None, opp_captured: int | None):
        self.letter = letter
        self.piece_count = piece_count
        self.king_count = king_count
        self.opp_captured = opp_captured

    def get_input(self):
        text = input()
        text = text.strip().capitalize()
        return text

    def receive_user_input(self, input):
        pass

    def send_input_to_game(self, input):
        pass



class Computer(Player):
    def __init__(self, letter, piece_count, king_count, opp_captured):
        super().__init__(letter, piece_count, king_count, opp_captured)


    def pieces_on_board(self, board):
        pieces_on_board = board.get_active_pieces()
        computer_pieces = []

        for p in pieces_on_board:
            piece = board.checkerboard[p]
            if piece.letter == self.letter:
                computer_pieces.append(p)
        return computer_pieces

    def random_moves(self, moves):
        return random.choice(moves)

    def make_computer_piece_choice(self,board):
        computer_pieces_on_board = self.pieces_on_board(board)
        computer_piece = self.random_moves(computer_pieces_on_board)
        #just the id / position
        return computer_piece



    def computer_move_choice(self, board):
        computer_move_choices = []

        computer_piece = self.make_computer_piece_choice(board)
        computer_piece_obj = board.checkerboard[computer_piece]
        computer_move_choices.extend(computer_piece_obj.check_moves(board))
        computer_move_choices.extend(computer_piece_obj.check_captures(board))

        computer_move = self.random_moves(computer_move_choices)

        return computer_move
