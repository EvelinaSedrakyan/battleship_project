BOARD_SIZE = 10

def create_empty_board():
    """Create an empty 10x10 board"""
    return [["~" for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

def print_board(board, reveal=False):
    """Print board in terminal. If reveal=True, show ships as 1."""
    print("  " + " ".join(str(i) for i in range(BOARD_SIZE)))
    for i, row in enumerate(board):
        display_row = []
        for cell in row:
            if cell == 1 and not reveal:
                display_row.append("~")
            else:
                display_row.append(str(cell))
        print(i, " ".join(display_row))

def mark_surrounding_misses(board, ship_coords):
    """Mark surrounding cells as miss ('M') for destroyed ship"""
    for x, y in ship_coords:
        for dx in [-1,0,1]:
            for dy in [-1,0,1]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE and board[nx][ny] == "~":
                    board[nx][ny] = "M"
