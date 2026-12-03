# Number Guessing Game

## Project Overview
The Number Guessing Game is a command-line application developed using Python. The application generates a random number within a predefined range (1–100) and allows users to guess the number through repeated attempts.

After each guess, the application provides feedback indicating whether the entered number is too high or too low. The game terminates when the user successfully identifies the generated number.

## Key Features
- Generates a random integer between 1 and 100 using Python's built-in `random` module.
- Accepts user input through the command line.
- Provides real-time feedback based on the user's guess.
- Supports multiple attempts until the correct number is identified.
- Terminates the game upon a successful guess.

## Technologies Used
- **Programming Language:** Python 3
- **Module:** Random
- **Development Environment:** Python IDLE / Any Python-compatible IDE

## Concepts Implemented
- Random number generation
- While loop for iterative execution
- Conditional statements (`if`, `elif`, `else`)
- User input handling
- Loop control using the `break` statement

## Project Structure

```text
Number-Guessing-Game/
│
├── number_guessing_game.py
└── README.md
```

## Installation and Execution

**Prerequisites:** Python 3.x installed on your system.

1. Clone the repository:

   ```bash
   git clone YOUR_REPOSITORY_URL
   ```

2. Navigate to the project directory:

   ```bash
   cd Number-Guessing-Game
   ```

3. Execute the Python script:

   ```bash
   python number_guessing_game.py
   ```

## Sample Execution

```text
Guess Number Between 1 to 100: 35
Too Low

Guess Number Between 1 to 100: 75
Too High

Guess Number Between 1 to 100: 55
Congratulations! You guessed the number.
```

## Learning Outcomes
This project demonstrates the implementation of fundamental Python programming concepts through a simple interactive application. It helped develop an understanding of loops, conditional logic, random number generation, and user input handling.

## Author
**Python Learning Journey**

Developed as part of my continuous practice in Python programming and problem-solving.
