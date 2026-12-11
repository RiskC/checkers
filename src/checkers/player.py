import random

class Player:
    def __init__(self, letter, piece_count: int | None, king_count: int| None, opp_captured: int | None):
        self.letter = letter
        self.piece_count = piece_count
        self.king_count = king_count
        self.opp_captured = opp_captured

    def get_input(self, board):
        text = input()
        text = text.strip().capitalize()
        valid_squares = board.get_playable_squares()
        if text not in valid_squares:
            print("Invalid move, try again!")
            return False
        return text

    def print_player_moves(self, player_input, board, captures_check):
        piece = board.get_square_contents(player_input)
        cap_landings = []
        for landings in piece.check_captures(board):
            cap_landings.append(landings[1])
        if captures_check:
            print(f'Captures: {cap_landings}\n')
        elif not captures_check and self.check_for_moves(board):
            print(f'Moves: {piece.check_moves(board)}\n')

    def get_player_move_decision(self, player_input, board, captures_check):
        pieces_have_moves = self.check_for_moves(board)
        if len(pieces_have_moves) < 1:
            return False

        piece = board.get_square_contents(player_input)
        capture_tuples = self.capture_tuples(piece, captures_check)
        if not capture_tuples and captures_check:
            print(" You can't capture with this piece!")
            return False
        moves = piece.check_moves(board)
        move_decision = self.get_input(board)

        bingo = ''
        for elements in capture_tuples:
            if move_decision == elements[1]:
                bingo = elements
                break
        if captures_check:
            if bingo:
                board.capture_piece(piece, bingo)
                print(board.print_board())
                self.check_multi_jump_player(board,piece)
                return piece.position
            else:
                print('Must input valid capture!')
                return False
        elif move_decision in moves:
            board.move_piece(piece, move_decision)
            print(board.print_board())
            return move_decision
        else:
            return False

    def pieces_on_board(self, board):
        pieces_on_board = board.get_active_pieces_ids()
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

    def mandatory_capture_check(self, board):
        friendly_pieces = self.pieces_on_board(board)
        possible_captures = []
        for piece in friendly_pieces:
            p = board.checkerboard[piece]
            if p.check_captures(board):
                possible_captures.append((p , p.check_captures(board)))
        return possible_captures

    def capture_tuples(self, piece, captures_check):
        for p, captures in captures_check:
            if p is piece:
                return captures
        return []

    def check_multi_jump_player(self, board, piece):
        while piece.check_captures(board):
            cap_landings = []
            for landings in piece.check_captures(board):
                cap_landings.append(landings[1])
            print(f'Must take additional captures: {cap_landings}')
            player_input = self.get_input(board)

            yay = None
            for element in piece.check_captures(board):
                if player_input == element[1]:
                    yay = element
                    break
            if yay is None:
                print("Invalid move, try again!")
                continue
            board.capture_piece(piece, yay)
            if board.king_piece(piece) is None:
                break
            print(board.print_board())
        return piece.position

class Computer(Player):
    def __init__(self, letter, piece_count, king_count, opp_captured):
        super().__init__(letter, piece_count, king_count, opp_captured)

    def random_moves(self, moves):
        return random.choice(moves)

    def check_multi_jump_computer(self, board, piece):
        while piece.check_captures(board):
            additional_captures = piece.check_captures(board)
            pick = self.random_moves(additional_captures)
            board.capture_piece(piece, pick)
            if board.king_piece(piece) is None:
                break
            print(board.print_board())

    def computer_move(self, board, captures_check):
        piece_has_move = self.check_for_moves(board)

        if len(piece_has_move) < 1:
            return False
        moves = []

        if captures_check:
            computer_selected_piece_obj = self.random_moves(captures_check)[0]
            moves.extend(computer_selected_piece_obj.check_captures(board))
            computer_selected_move = self.random_moves(moves)
            board.capture_piece(computer_selected_piece_obj, computer_selected_move)
            print(board.print_board())

            self.check_multi_jump_computer(board,computer_selected_piece_obj)
            print(f'Computer moved to {computer_selected_piece_obj.position}.')
            return computer_selected_piece_obj

        else:
            computer_selected_piece = self.random_moves(piece_has_move)
            computer_selected_piece_obj = board.checkerboard[computer_selected_piece]
            moves.extend(computer_selected_piece_obj.check_moves(board))
            computer_selected_move = self.random_moves(moves)
            computer_piece_obj = board.checkerboard[computer_selected_piece]
            board.move_piece(computer_piece_obj, computer_selected_move)
            print(board.print_board())
            print(f'Computer moved {computer_selected_piece} to {computer_selected_move}.')
            return computer_selected_piece_obj
