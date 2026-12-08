import sys
from checkers.board import Board
from checkers.piece import Piece
from checkers.player import Computer, Player


def game() -> str:

    print("Welcome to checkers!\n")
    print("will you be playing the computer or with a friend today?\n")
    # will use later after we get one player vs cpu working
    print("if playing against the computer, input 0, if with a friend, input 1")
    num_of_players = input()

    if num_of_players == '0':

        print("would you like to be x or o")
        print("please input 'x' or 'o'")
        x_or_o = input()
        if x_or_o == 'x':
            player = Player('x', 12,0,0)
            computer = Computer('o',12,0,0)
        else:
            player = Player('o', 12, 0 ,0)
            computer = Computer('x', 12, 0 ,0)

    else:
        #edge case for 2 players to add later on
        print("only single player right now sorry!")
        sys.exit(1)

    board = Board()
    board.initialize_pieces(player)


    print(board.print_board())
    print("\nWhat will be your first move?")
    print("Please input the position of the piece you would like to move, in letters and digits, from A1 to H8")

    while board.get_active_pieces() != None:
        move = input()
        move = move.strip().capitalize()
        piece = board.get_square_contents(move)

        if piece.check_moves(board) and piece.check_captures(board):
            print(f'moves: {piece.check_moves(board)} captures: {piece.check_captures(board)}\n')
        elif piece.check_moves(board) and not piece.check_captures(board):
            print(f'moves: {piece.check_moves(board)}\n')
        elif not piece.check_moves(board) and piece.check_captures(board):
            print(f'{piece.check_captures(board)}\n')
        else:
            print('do we have a winnner?!')
            break



        print(f"you can move '{piece.position}' to the positions printed above\n")
        old_position = f'{piece.position}'
        print('If you wish to capture a piece, type 1, if not type 0\n')
        decision = input()

        if decision == '0':
            print('input the position you wish to move to')
            move = player.get_input()
            if move in piece.check_moves(board):
                board.move_piece(piece, move)
                print(board.print_board())
                print(f'\n{old_position} moved to {move}')
            else:
                print("Invalid move. Please try again. Remember letters and numbers to pick your piece")
                continue
        elif decision == '1':
            print('first input the position of the piece you would like to capture')
            opp_captured_input = player.get_input()
            print('now please input the position you will land at')
            landing_pos = player.get_input()
            if landing_pos == (piece.check_captures(board))[0][1]:
                board.capture_piece(piece, landing_pos)
                print(board.print_board())
                print(f'\n{opp_captured_input} captured by {old_position}')
        else:
            print('invalid input')
            continue


        computer_selected_piece, computer_selected_move, move_type = computer.computer_move(board)
        computer_piece_obj = board.checkerboard[computer_selected_piece]
        print(computer_selected_piece)
        print(computer_selected_move)
        print(computer_piece_obj)

        if move_type == 'move':
            board.move_piece(computer_piece_obj, computer_selected_move)
            print(board.print_board())
            print(f'computer moved {computer_selected_piece} to {computer_selected_move}')
        elif move_type == 'capture':
            board.capture_piece(computer_piece_obj, computer_selected_move)
            print(board.print_board())
            print(f'computer moved {computer_selected_piece} to {computer_selected_move}')

        print("your move. input another move, in letters and digits")



    print('player x is the winner!')
    return 'thanks for playing!'
