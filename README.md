# Rock Paper Scissors

A simple command-line Rock-Paper-Scissors game built using Python.

## About the Game

Play the classic Rock-Paper-Scissors game against the computer. Choose your move, see the computer's selection, and try to win!

## Requirements

- Python 3 installed on your computer.
- A terminal or command prompt.

No external Python libraries are required.

## How to Run

1. Clone this repository or download the project files.
2. Open a terminal in the project directory.
3. Run the following command:

   ```bash
   python main.py
   ```

   On Windows, you can also use:

   ```powershell
   py main.py
   ```

## How to Play

1. Run the game using the command above.
2. Enter your choice: `rock`, `paper`, or `scissors`.
3. The computer randomly selects its choice.
4. The game displays both choices and announces the result.
5. Enter `0` when prompted to play again. Enter another value to exit.

## Game Rules

| Your Choice | Computer's Choice | Result |
|---|---|---|
| Rock | Scissors | You win |
| Paper | Rock | You win |
| Scissors | Paper | You win |
| Same choice | Same choice | Tie |

The player who selects the winning combination wins the round.

## Scoring

- Win: +2 points
- Lose: -2 points
- Tie: No change in score

## Technologies Used

- Python
- Dictionaries
- Conditional statements
- Loops
- Random module

## Author

Tina Pal