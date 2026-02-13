Password Guessing Game (Python)
📌 Overview

This is a simple command-line password guessing game written in Python.
The player selects a difficulty level and tries to guess the secret word.
After each wrong guess, the game provides a hint showing correctly guessed letter positions.

🎮 How the Game Works

Player chooses a difficulty level:

Easy

Medium

Hard

The program randomly selects a secret word from the chosen difficulty.

Player keeps guessing until they find the correct word.

After each wrong guess, a hint is shown:

Correct letters in correct position are shown.

Unknown letters are shown as _.

🛠 Requirements

Python 3.x

No external libraries required (uses built-in random module)

▶ How to Run

Clone this repository:

git clone https://github.com/your-username/your-repo-name.git


Go to the project folder:

cd your-repo-name


Run the script:

python filename.py

📂 Difficulty Word Lists

Easy: apple, banana, mango

Medium: tiger, lion, elephant

Hard: ninad, ratri, nirat

💡 Example Gameplay
welcome to the password guessin game..
choose a difficulty level
enter difficulty: easy
guess the correct word
enter the guess: mango
hint=_a___

🚀 Features

Random word selection

Difficulty levels

Unlimited attempts

Hint system

Tracks number of attempts

🔧 Future Improvements

Add attempt limits

Add score system

Add GUI version

Add more words

📜 License

This project is open-source and free to use.