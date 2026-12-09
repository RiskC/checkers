import random
import sys
from ast import Return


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

    def print_player_moves(self, player_input, board):
        piece = board.get_square_contents(player_input)

        if piece.check_moves(board) and piece.check_captures(board):
            print(f'moves: {piece.check_moves(board)} captures: {piece.check_captures(board)}\n')
        elif piece.check_moves(board) and not piece.check_captures(board):
            print(f'moves: {piece.check_moves(board)}\n')
        elif not piece.check_moves(board) and piece.check_captures(board):
            print(f'captures: {piece.check_captures(board)}\n')
        else:
            print('do we have a winner..?!')

    def get_player_move_decision(self, player_input, board):
        piece_has_move = self.check_for_moves(board)
        if len(piece_has_move) < 1:
            print('you ran out of moves...you lost!')
            sys.exit(1)

        piece = board.get_square_contents(player_input)
        moves = piece.check_moves(board)
        move_decision = self.get_input()
        capture = piece.check_captures(board)

        bingo = ''
        for c in capture:
            if move_decision in c:
                bingo = c


        if move_decision in moves:
            board.move_piece(piece, move_decision)
            print(board.print_board())

        elif move_decision in bingo:
            board.capture_piece(piece, bingo)
            print(board.print_board())
        else:
            print('invalid move. please input a valid move')


    def pieces_on_board(self, board):
        pieces_on_board = board.get_active_pieces()
        pieces = []

        for p in pieces_on_board:
            piece = board.checkerboard[p]
            if piece.letter == self.letter:
                pieces.append(p)
        return pieces

    def update_piece_count(self, board):
        pieces = self.pieces_on_board(board)
        self.piece_count = len(pieces)

    def check_for_moves(self, board):
        pieces = self.pieces_on_board(board)
        piece_has_move = []
        for piece in pieces:
            p = board.checkerboard[piece]
            if p.check_moves(board) or p.check_captures(board):
                piece_has_move.append(piece)
        return piece_has_move

class Computer(Player):
    def __init__(self, letter, piece_count, king_count, opp_captured):
        super().__init__(letter, piece_count, king_count, opp_captured)


    def random_moves(self, moves):
        return random.choice(moves)


    def computer_move(self, board):
        piece_has_move = self.check_for_moves(board)

        if len(piece_has_move) < 1:
            print("computer ran out of moves...You Win!")
            sys.exit(1)

        computer_selected_piece = self.random_moves(piece_has_move)
        computer_selected_piece_obj = board.checkerboard[computer_selected_piece]

        moves = []
        moves.extend(computer_selected_piece_obj.check_moves(board))
        moves.extend(computer_selected_piece_obj.check_captures(board))

        computer_selected_move = self.random_moves(moves)
        computer_piece_obj = board.checkerboard[computer_selected_piece]


        if type(computer_selected_move) == str:
            board.move_piece(computer_piece_obj, computer_selected_move)
            print(board.print_board())
            print(f'computer moved {computer_selected_piece} to {computer_selected_move}')
        elif type(computer_selected_move) == tuple:
            board.capture_piece(computer_piece_obj, computer_selected_move)
            print(board.print_board())
            print(f'computer moved {computer_selected_piece} to {computer_selected_move}')
        else:
            print('error...or did you beat the computer?')
            sys.exit(1)
