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

    while player.piece_count != 0 and computer.piece_count != 0:
        move = player.get_input()
        player.print_player_moves(move, board)
        print(f"you can move {move} to the positions printed above\n")
        old_position = move
        print("where would you like to move this piece?")
        player.get_player_move_decision(move, board)
        print(f"{old_position} moved to x!")

        computer.computer_move(board)
        player.update_piece_count(board)
        computer.update_piece_count(board)
        print("your move. input another move, in letters and digits")
    if player.piece_count == 0:
        print('the computer has won. better luck next time!')
    else:
        print('you won!!! congratulations :) thanks for playing!')
