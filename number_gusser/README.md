# Number Guesser Game 🎯

A simple command-line number guessing game built with Python. The player tries to guess a randomly generated number between 0 and 100 with feedback after each attempt.

## 🚀 Features
- Random number generation (0–100)
- Hint system (too high / too low)
- Score system based on number of attempts
- Persistent best score tracking via file
- Simple replay system

## 🧠 How It Works
- A random target number is generated.
- Player keeps guessing until correct or exits.
- Score decreases with each attempt.
- Scores are saved in `score.txt`.
- Best score is always tracked.

## 📂 Project Structure
```
number_guesser/
|__ main.py
|__ README.md
```

## ▶️ Run the Game
```bash
python main.py
```

## 📊 Scoring System

- Start score: `100`
- Each wrong guess: `-10 points`
- Minimum score: `0`

## 📌 Notes

- Enter `0` anytime to exit the game.
- Scores are stored locally in `data/score.txt`.

## 🛠 Tech Stack

- Python 3
- Enum (for result handling)
- File I/O (for persistent score storage)