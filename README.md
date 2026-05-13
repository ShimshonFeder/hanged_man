# Hanged Man Game

A classic word-guessing game played in the terminal.

## How to Play

1. Run the program and choose **1** to start a game (or **2** to quit).
2. A random word is selected — you have **10 attempts** to guess it.
3. Each round, enter a single letter.
4. A correct guess reveals the letter in the word, a wrong guess costs one attempt.
5. Win by revealing all letters before attempts run out.

## Game Flow

- Invalid input → prompted to try again
- Already-guessed letter → reminded and prompted again
- All letters revealed → **YOU WIN!**
- Attempts reach 0 → **YOU LOSE!**
- And game → **word is revealed**
