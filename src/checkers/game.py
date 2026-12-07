
from checkers.board import Board
from checkers.piece import Piece
from checkers.player import Player


def game() -> str:
    print("Welcome to checkers!\n")
    print("will you be playing the computer or with a friend today?\n")
    # will use later after we get one player vs cpu working
    print("if playing against the computer, input 0, if with a friend, input 1")
    num_of_players = input()

    if num_of_players == '0':
        print("would you like to be x's or o's")
        x_or_o = input()
    else:
        #edge case for 2 players to add later on
        x_or_o = input()

    board = Board()
    board.initialize_pieces(x_or_o)
    print(board.print_board())
    print("\nWhat will be your first move?")
    print("Please input the position of the piece you would like to move, in letters and digits, from A1 to H8")

    while board.active_pieces != None:
        move = input()
        move = move.strip().capitalize()

        piece = board.get_square_contents(move)


        print(piece.check_moves(board))
        print(f"you can move '{piece.position}' to the positions printed above")
        move = input()
        board.move_piece(piece,move)

        print(board.print_board())
        print("your move. input another move, in capital letters and digits")





    print('player x is the winner!')
    return 'thanks for playing!'
