from checkers.board import Board
from checkers.piece import Piece
from checkers.player import Computer, Player


def game() -> str:
    print("Welcome to checkers!\n")

    print("would you like to be x or o")
    print("please input 'x' or 'o'")
    x_or_o = input()
    if x_or_o == 'x':
        player = Player('x', 12,0,0)
        computer = Computer('o',12,0,0)
    else:
        player = Player('o', 12, 0 ,0)
        computer = Computer('x', 12, 0 ,0)

    board = Board()
    board.initialize_pieces(player)
    print(board.print_board())
    print("\nWhat will be your first move?")
    print("Please input the position of the piece you would like to move, in letters and digits, from A1 to H8")

    while player.piece_count != 0 and computer.piece_count != 0:
        if len(player.check_for_moves(board)) < 1:
            print("you ran out of moves. the computer won!")
            break
        captures_check = player.mandatory_capture_check(board)
        move = player.get_input(board)
        if move == False:
            continue
        if move not in player.pieces_on_board(board):
            print('that piece is not yours')
            continue
        piece = board.get_square_contents(move)
        if captures_check and not player.capture_tuples(piece, captures_check):
            print('that piece cant capture, pick another')
            continue

        player.print_player_moves(move, board, captures_check)
        print(f"you can move {move} to the positions printed above\n")
        old_position = move
        print("where would you like to move this piece?")

        player_move = player.get_player_move_decision(move, board,captures_check)
        if player_move == False:
            continue
        print(f"you moved {old_position} to {player_move}")
        piece = board.checkerboard[player_move]
        board.king_piece(piece)

        computer_captures_check = computer.mandatory_capture_check(board)
        computer_move = computer.computer_move(board, computer_captures_check)
        if computer_move == False:
            print('computer ran out of moves, you win!')
            break
        board.king_piece(computer_move)
        player.update_piece_count(board)
        computer.update_piece_count(board)
        print("your move. input another move, in letters and digits")

    if player.piece_count == 0 or len(player.check_for_moves(board)) == 0:
        print('the computer has won. better luck next time!')
    else:
        print('you won!!! congratulations :) thanks for playing!')
