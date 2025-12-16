import csv
from src.utils import BOARD_SIZE, create_empty_board

SHIP_SIZES = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]

def parse_coordinates(input_str):
    """Convert string 'x,y x,y ...' into list of tuples"""
    try:
        coords = []
        for part in input_str.strip().split():
            x, y = map(int, part.split(","))
            if 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE:
                coords.append((x, y))
            else:
                return None
        return coords
    except:
        return None

def is_valid_ship(board, coords, size):
    """Check ship size, straightness, continuity, and adjacency"""
    if len(coords) != size:
        print(f"Ship must be size {size}.")
        return False
    xs = [x for x, _ in coords]
    ys = [y for _, y in coords]
    # Check straight line
    if not (len(set(xs)) == 1 or len(set(ys)) == 1):
        print("Ship must be a straight line.")
        return False
    # Check consecutive
    if len(set(xs)) == 1:
        if sorted(ys) != list(range(min(ys), max(ys)+1)):
            print("Coordinates must be consecutive.")
            return False
    else:
        if sorted(xs) != list(range(min(xs), max(xs)+1)):
            print("Coordinates must be consecutive.")
            return False
    # Check adjacency (no touching ships)
    for x, y in coords:
        for dx in [-1,0,1]:
            for dy in [-1,0,1]:
                nx, ny = x+dx, y+dy
                if 0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE and board[nx][ny] == 1:
                    # For size 1 ships, allow diagonal separation
                    if size == 1 and abs(dx) == 1 and abs(dy) == 1:
                        continue
                    print("Ships cannot touch even diagonally.")
                    return False
    return True

def place_ship(board, coords):
    """Mark ship on board"""
    for x, y in coords:
        board[x][y] = 1

def print_board(board, reveal=True):
    """Print board to console"""
    print("  " + " ".join(str(i) for i in range(BOARD_SIZE)))
    for i, row in enumerate(board):
        line = []
        for cell in row:
            if cell == 0:
                line.append("~")
            elif cell == 1:
                line.append("O" if reveal else "~")
            else:
                line.append(str(cell))
        print(f"{i} " + " ".join(line))

def input_player_ships():
    """Main function to input all player ships"""
    board = create_empty_board()
    all_ships = []
    print("Enter ships in format: x,y x,y ...")
    for size in SHIP_SIZES:
        while True:
            print_board(board)
            inp = input(f"Enter coordinates for ship size {size}: ")
            coords = parse_coordinates(inp)
            if coords and is_valid_ship(board, coords, size):
                place_ship(board, coords)
                all_ships.append(coords)
                break
            else:
                print("Invalid input, try again.")
    # Save to CSV
    with open("data/player_ships.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["ship_id","coordinates"])
        for idx, ship in enumerate(all_ships, start=1):
            writer.writerow([idx," ".join(f"{x},{y}" for x,y in ship)])
    print("Player ships saved to data/player_ships.csv")
    return all_ships

if __name__ == "__main__":
    input_player_ships()
