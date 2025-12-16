import csv
import random
from src.utils import BOARD_SIZE

SHIP_SIZES = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]

def create_empty_board():
    """Create an empty 10x10 board"""
    return [[0 for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

def is_valid_ship(board, coords):
    """
    Check that the ship:
    - is within the board
    - does not touch other ships (including diagonals)
    """
    for x, y in coords:
        # Check board boundaries
        if not (0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE):
            return False
        # Check neighboring cells
        for dx in [-1, 0, 1]:
            for dy in [-1, 0, 1]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE:
                    if board[nx][ny] == 1:
                        return False
    return True

def place_ship(board, coords):
    """Mark the ship on the board"""
    for x, y in coords:
        board[x][y] = 1

def generate_ship(size, board):
    """Generate a single ship randomly"""
    while True:
        if random.choice([True, False]):  # horizontal
            x = random.randint(0, BOARD_SIZE - 1)
            y = random.randint(0, BOARD_SIZE - size)
            coords = [(x, y + i) for i in range(size)]
        else:  # vertical
            x = random.randint(0, BOARD_SIZE - size)
            y = random.randint(0, BOARD_SIZE - 1)
            coords = [(x + i, y) for i in range(size)]
        if is_valid_ship(board, coords):
            place_ship(board, coords)
            return coords

def generate_bot_ships():
    """Generate all bot ships and save to CSV"""
    board = create_empty_board()
    all_ships = []

    for size in SHIP_SIZES:
        ship = generate_ship(size, board)
        all_ships.append(ship)

    # Save to CSV
    with open("data/bot_ships.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ship_id", "coordinates"])
        for idx, ship in enumerate(all_ships, start=1):
            writer.writerow([idx, " ".join(f"{x},{y}" for x, y in ship)])

    print("Bot ships saved to data/bot_ships.csv")
    return all_ships

if __name__ == "__main__":
    generate_bot_ships()
