# Battleship Game (Console Version)

## Input Format
The player enters ship coordinates in the format:
x,y x,y x,y ...
Each pair represents a cell on the board.
Coordinates must be integers from 0 to 9.
Ships must be placed in a straight line (horizontal or vertical).
Example:
2,0 2,1 2,2 2,3
For attacks, the player enters a single coordinate:
x,y


## Ship Placement Validation
Ship placement is validated using the following rules:
- The number of coordinates must match the ship size.
- All coordinates must be aligned horizontally or vertically.
- Coordinates must be consecutive.
- Ships must not touch each other, even diagonally.
- All coordinates must be inside the board (0–9).
If any rule is violated, the user is asked to re-enter the ship.


## Game State Update and Display
The game maintains three boards:
- Player board (player ships and bot attacks)
- Bot board (hidden, only shows player attacks)
- Attack boards to track hits and misses
Boards are updated after each move:
- 'X' indicates a hit
- 'M' indicates a miss
- '~' indicates an unknown cell
The current game state is printed to the console every turn.
All turns are also saved to `data/game_state.csv`.


## Design Decisions and Trade-offs
- The game is console-based for simplicity and clarity.
- Ship positions are stored as lists of coordinate tuples.
- CSV files are used for persistence instead of a database.
- The bot uses a simple state-based AI (random, follow, axis).
- Readability and correctness were prioritized over performance.

## Outputs
The `outputs/` directory is reserved for optional future outputs (logs, summaries).
Currently, all required game data is stored in the `data/` directory.

