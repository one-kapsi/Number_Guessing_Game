# Number Guessing Game (CLI)

This is  a project found in roadmap.sh (https://roadmap.sh/projects/number-guessing-game)

This application is a simple CLI game, where the user needs to guess the number that was randomly selected by the computer.
There are 3 difficulty levels (each level will grant user different number of chances)

With this project I have implemented ```try/except``` for the first time
I have also used previous experience in ```While``` loops

---

## Features

* Players can choose their preferred challenge level before each round:
  * **Easy:** 10 chances
  * **Medium:** 5 chances (Default)
  * **Hard:** 1 chance
* After winning or running out of chances, the game asks the player if they want to play again without exiting the application.
* The game provides instant guidance after an incorrect guess, indicating whether the secret number is *higher* or *lower*.
* Implemented a `try/except` block structure. If the user enters letters, symbols, or accidentally hits Enter without typing a number, the application elegantly catches the error and prompts for a valid input instead of crashing.

---

## Tech Stack

* **Python 3.x** – Core programming language.
* **Random Module** – Built-in library used for generating the random numbers (`randint`).

---

## Installation & Setup

### 1. Clone the Repository
Clone this repository to your local machine using Git, then navigate into the project directory.

### 2. Run the Game
Since this project relies entirely on Python's built-in libraries (`random`), there is no need to install external dependencies or configure a virtual environment. You can run it directly from your terminal:

```bash
python guessing_game.py
```
### 3. Have Fun :) 

## Usage Guide

When you start the game it will print the rules - then you will be able to select the difficulty. After that you will be able to guess the number 

### Example Gameplay

```bash
---Welcome to the guessing game!---
Rules: Select difficulty level:
1) Easy - 10 chances
2) Medium - 5 chances
3) Hard - 1 chance
---Select number between 1 and 100---
---When you guess correctly you win!---

Enter your difficulty level: 2
Selected difficulty: 2
You have 5 chances

Enter your guess: 50
You guessed too low!
You have 4 chances

Enter your guess: abc
enter valid number between 1 and 100

Enter your guess: 75
You guessed correctly!

Would you like to play again? (y/n): n

```
## What I have learnt

* **Practiced `While` loops**. I have reminded myself about the logic and tried to implement the loop for restarting the game (successfully)
* **I used `try/except`** to handle potential user errors in the inputs
