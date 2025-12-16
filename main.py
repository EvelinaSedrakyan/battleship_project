from src.ship_input import input_player_ships
from src.bot_generation import generate_bot_ships
from src.gameplay import init_game_state, save_turn, player_attack, bot_attack, display_boards, check_victory
from src.utils import create_empty_board

def main():
    print("=== Battleship ===")
    
    # Part 1: Player input
    player_ships=input_player_ships()
    
    # Part 2: Bot ships
    bot_ships=generate_bot_ships()
    
    # Initialize boards
    player_board=create_empty_board()
    bot_board=create_empty_board()
    for x,y in [c for ship in player_ships for c in ship]:
        player_board[x][y]=1
    for x,y in [c for ship in bot_ships for c in ship]:
        bot_board[x][y]=1

    player_attack_board=create_empty_board()
    bot_attack_board=create_empty_board()

    init_game_state()
    turn=1
    while True:
        print(f"\n=== Turn {turn} ===")
        display_boards(bot_attack_board, player_attack_board)
        p_move,p_hit=player_attack(bot_board, bot_ships, player_attack_board)
        b_move,b_hit=bot_attack(player_board, player_ships, bot_attack_board)
        save_turn(turn, p_move, p_hit, b_move, b_hit, bot_attack_board, player_attack_board)
        if check_victory(bot_board):
            print("Congratulations! You win!")
            break
        if check_victory(player_board):
            print("All your ships destroyed. Bot wins!")
            break
        turn+=1

if __name__=="__main__":
    main()
