def is_valid_sudoku(board):
    # строки
    for row in board:
        seen = set()
        for x in row:
            if x == ".":
                continue
            if x in seen:
                return False
            seen.add(x)

    # столбцы
    for col in range(9):
        seen = set()
        for row in range(9):
            x = board[row][col]
            if x == ".":
                continue
            if x in seen:
                return False
            seen.add(x)

    # блоки 3x3
    for block_row in range(0, 9, 3):
        for block_col in range(0, 9, 3):
            seen = set()

            for i in range(3):
                for j in range(3):
                    x = board[block_row + i][block_col + j]

                    if x == ".":
                        continue
                    if x in seen:
                        return False
                    seen.add(x)

    return True
