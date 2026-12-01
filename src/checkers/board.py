
def board():

    column_n:int = 8
    row_n: int = 8

    columns: list = []
    rows: list = []


    top_border: str = " _______________ "
    bottom_border: str = " ⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺⎺ "
    no_piece_border: str = "_"
    side_border: str = "|"

    for i in range(row_n):

        if i != 7:
            for j in range(column_n):
                columns.append(side_border)
                columns.append(no_piece_border)
            columns.append(side_border)
            columns.append("\n")
        else:
            for j in range(column_n):
                columns.append(side_border)
                columns.append(" ")
            columns.append(side_border)


    print(top_border)
    print(f"{''.join(columns)}")
    print(bottom_border)
