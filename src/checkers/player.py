from ast import Return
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


    def computer_move(self, board):
        computer_pieces = self.pieces_on_board(board)

        piece_has_move = []

        for piece in computer_pieces:
            p = board.checkerboard[piece]
            if p.check_moves(board) or p.check_captures(board):
                piece_has_move.append(piece)
            else:
                print('computer thinking...')

        computer_selected_piece = self.random_moves(piece_has_move)
        computer_selected_piece_obj = board.checkerboard[computer_selected_piece]
        moves = []
        moves.extend(computer_selected_piece_obj.check_moves(board))
        moves.extend(computer_selected_piece_obj.check_captures(board))

        computer_selected_move = self.random_moves(moves)

        if type(computer_selected_move) == str:
            return (computer_selected_piece,computer_selected_move, 'move')
        if type(computer_selected_move) == tuple:
            return (computer_selected_piece,computer_selected_move, 'capture')
