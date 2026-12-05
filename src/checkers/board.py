def board():

    column_n:int = 8
    row_n: int = 8
    board_grid:dict = {}

    #nested loop to create the board dictionary
    for i in range(row_n):

        for j in range(column_n):
            id = chr(ord('A')+i) + f'{j+1}'
            board_grid[id] = None
    return board_grid


def print_board():

    squares: list = []

    top_border: str = " _______________ "
    bottom_border: str = " ⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺ "


    side_border: str = "|"
    square = "|_"

    board_grid = board()

    # i is digit, j is letter for board_keys ids

    for i in range(8,0,-1):
        for j in range(8):
            id = chr(ord('A')+j) + f'{i}'

            if board_grid[id] != None:
                # look up what the piece holds and print it
                pass
            elif board_grid[id] == None and i == 1:
                squares.append(side_border)
                squares.append(" ")
            else:
                squares.append(square)
        if i != 1:
            squares.append(side_border)
            squares.append("\n")
        else:
            squares.append(side_border)


    return f'{top_border}\n{"".join(squares)}\n{bottom_border}'
