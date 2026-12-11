# TerminalCheckers

## Description 
American Checkers / English Draughts on a 8x8 board played in the terminal via CLI! Currently, only single player against a computer.
### Rules
- 8x8 board, 64 squares, game is played only on the 'dark' squares
- 24 game pieces, 12 per player
- Diagonal moves only
- Lowercase x's and o's are Men, uppercase X's and O's are Kings
- Men pieces can only move forward diagonally toward the opponent 
- Men become Kings once they reach the opposite end of the board aka King's Row
- King Pieces can move forward and backwards diagonally 
- If a capture is available on the board, the player must take the capture 
- If there are several captures available, the player has the choice of which capture
### How To Play 
- Player is prompted to input a piece they would like to move. A move is denoted by a letter followed by a number, eg 'B4' or 'C3'.
- The board will be printed to the terminal to show updated piece position or piece promotion.
- The game will continue until a player is awarded the winner, either by the opposing player running out of pieces or moves.
## Motivation
While studying, I would catch myself playing checkers on the internet...so I figured why not build checkers to play in the terminal instead! 
## Quick Start
You will need **Python** and the **uv package manager** installed. 
### Clone:
```git clone https://github.com/RiskC/checkers.git```
### Change directory to checkers:
```cd checkers```
### Play it!
```uv run checkers```
## Roadmap
  - Add a two player option
  - Add a real game algorithm 
  - Difficulty option 
  - Terminal GUI (like python curses)
