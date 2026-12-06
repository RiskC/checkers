from checkers.board import Board



def game() -> str:

    print("Welcome to checkers\n")

    # player only can play the computer right now, has the option of x's or o's


    # use sys argv as input to answer above question
    # then print starting board
    board = Board()


    print(board.print_board())

    board.initialize_pieces()

    print(board.print_board())


    #init two players
    return 'bye'
