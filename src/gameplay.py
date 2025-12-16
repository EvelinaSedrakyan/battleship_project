import csv
import random
from src.utils import BOARD_SIZE, print_board, mark_surrounding_misses

# Game state functions

def init_game_state():
    with open("data/game_state.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["turn", "player_move", "player_hit", "bot_move", "bot_hit", "player_board", "bot_board"])

def save_turn(turn, player_move, player_hit, bot_move, bot_hit, player_board, bot_board):
    with open("data/game_state.csv", "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            turn,
            f"{player_move[0]},{player_move[1]}", "Hit" if player_hit else "Miss",
            f"{bot_move[0]},{bot_move[1]}", "Hit" if bot_hit else "Miss",
            board_to_string(player_board),
            board_to_string(bot_board)
        ])

def board_to_string(board):
    return " ".join("".join(str(c) for c in row) for row in board)

def display_boards(player_view, bot_view):
    print("\nPlayer Board:")
    print_board(player_view, reveal=True)
    print("\nBot Board (your attacks):")
    print_board(bot_view, reveal=False)

def check_victory(board):
    """Returns True if all ships on board are destroyed"""
    for row in board:
        if 1 in row:
            return False
    return True

# Player attack

def player_attack(bot_board, bot_ships, attack_board):
    while True:
        inp = input("Enter attack coordinates x,y: ")
        try:
            x, y = map(int, inp.strip().split(","))
            if 0 <= x < BOARD_SIZE and 0 <= y < BOARD_SIZE:
                if attack_board[x][y] != "~":
                    print("Already attacked.")
                    continue
                hit = bot_board[x][y] == 1
                attack_board[x][y] = "X" if hit else "M"
                if hit:
                    bot_board[x][y] = 0  
                    for ship in bot_ships:
                        if (x, y) in ship and all(attack_board[sx][sy] == "X" for sx, sy in ship):
                            mark_surrounding_misses(attack_board, ship)
                return (x, y), hit
        except:
            print("Invalid input.")

# Bot AI

class BotAI:
    def __init__(self):
        self.mode = "random"
        self.first_hit = None
        self.axis = None

    def get_candidates(self, board):
        return [(x, y) for x in range(BOARD_SIZE) for y in range(BOARD_SIZE) if board[x][y] == "~"]

    def adjacent_cells(self, x, y, board):
        cells = []
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x+dx, y+dy
            if 0 <= nx < BOARD_SIZE and 0 <= ny < BOARD_SIZE and board[nx][ny] == "~":
                cells.append((nx, ny))
        return cells

    def axis_cells(self, x, y, axis, board):
        cells = []
        if axis == "h":
            for dy in [-1,1]:
                ny = y + dy
                while 0 <= ny < BOARD_SIZE and board[x][ny] == "~":
                    cells.append((x, ny))
                    ny += dy
        elif axis == "v":
            for dx in [-1,1]:
                nx = x + dx
                while 0 <= nx < BOARD_SIZE and board[nx][y] == "~":
                    cells.append((nx, y))
                    nx += dx
        return cells

    def select_move(self, player_board, player_ships, bot_attack_board):
        move = None
        if self.mode == "random":
            candidates = self.get_candidates(bot_attack_board)
            if candidates:
                move = random.choice(candidates)
        elif self.mode == "follow":
            moves = self.adjacent_cells(*self.first_hit, bot_attack_board)
            if moves:
                move = random.choice(moves)
            else:
                self.mode = "random"
                self.first_hit = None
        elif self.mode == "axis":
            moves = self.axis_cells(*self.first_hit, self.axis, bot_attack_board)
            if moves:
                move = random.choice(moves)
            else:
                self.mode = "random"
                self.first_hit = None
                self.axis = None

        if move is None:
            candidates = self.get_candidates(bot_attack_board)
            if not candidates:
                return (None, False)
            move = random.choice(candidates)

        x, y = move
        hit = player_board[x][y] == 1
        bot_attack_board[x][y] = "X" if hit else "M"

        if hit:
            player_board[x][y] = 0  
            for ship in player_ships:
                if (x, y) in ship:
                    if all(bot_attack_board[sx][sy] == "X" for sx, sy in ship):
                        mark_surrounding_misses(bot_attack_board, ship)
                        self.mode = "random"
                        self.first_hit = None
                        self.axis = None
                    else:
                        if not self.first_hit:
                            self.first_hit = (x, y)
                            self.mode = "follow"
                        elif self.mode == "follow":
                            fx, fy = self.first_hit
                            self.axis = "h" if fx == x else "v"
                            self.mode = "axis"
                    break

        return (x, y), hit

bot_ai = BotAI()

def bot_attack(player_board, player_ships, bot_attack_board):
    move, hit = bot_ai.select_move(player_board, player_ships, bot_attack_board)
    if move is None:
        print("Bot has no moves left.")
        return (0,0), False
    print(f"Bot attacks ({move[0]},{move[1]}) - {'Hit' if hit else 'Miss'}")
    return move, hit
