# Memory Match Game

A single-player Memory Match Game developed in Python using Object-Oriented Programming and Tkinter.

The objective is to find all matching card pairs while completing the game with as few attempts and as little time as possible.

## Features

- **Three difficulty levels:**
  - Easy: 3 × 4 board (6 pairs)
  - Medium: 4 × 4 board (8 pairs)
  - Hard: 4 × 6 board (12 pairs)
- Player name validation.
- Randomly shuffled cards for every new game.
- Automatic matching and mismatch detection.
- Timer starts when the first card is revealed.
- Attempts counter and elapsed-time tracking.
- Automatic score calculation.
- Results screen after completing a game.
- Persistent score storage using JSON.
- Difficulty-based leaderboard with ranking and tie-breaking.
- Restart and return-to-menu functionality.
- Instructions screen.

## Technologies Used

- Python 3
- Tkinter
- JSON
- Git and GitHub

## Project Structure

```text
Memory-Match-Game/
│
├── game/
│   ├── __init__.py
│   ├── card.py
│   ├── board.py
│   ├── game.py
│   ├── score_manager.py
│   ├── score_repository.py
│   ├── leaderboard.py
│   └── game_controller.py
│
├── gui/
│   ├── __init__.py
│   ├── app.py
│   ├── main_menu.py
│   ├── setup_screen.py
│   ├── game_screen.py
│   ├── results_screen.py
│   ├── leaderboard_screen.py
│   └── instructions_screen.py
│
├── tests/
│
├── docs/
│   └── screenshots/
│
├── data/
│
├── main.py
├── .gitignore
└── README.md
```

## How to Run

### Requirements

- Python 3 installed.
- Tkinter available with your Python installation.

### Installation

Clone the repository:

```bash
git clone https://github.com/Ahmedsamy2003/Memory-Match-Game.git
```

Navigate to the project directory:

```bash
cd Memory-Match-Game
```

Create and activate a virtual environment (recommended):

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Run the Game

```bash
python main.py
```

## Scoring System

The score considers the selected difficulty, number of attempts, and completion time.

| Difficulty | Base Score |
|---|---:|
| Easy | 1000 |
| Medium | 2000 |
| Hard | 3000 |

Penalties:

- 50 points for every attempt above the minimum required number of pairs.
- 2 points for every elapsed second.
- Total penalty is capped at 999 points.

**Formula:**

```text
Extra Attempts = Attempts - Number of Pairs

Attempt Penalty = Extra Attempts × 50

Time Penalty = Completion Time in Seconds × 2

Total Penalty = Minimum of (Attempt Penalty + Time Penalty, 999)

Final Score = Base Score - Total Penalty
```

The score is always positive, and each difficulty has its own score range.

## Leaderboard

Completed game results are stored in a JSON file and loaded again when the application starts.

Leaderboard ranking follows these rules:

1. Higher score comes first.
2. If scores are equal, faster completion time comes first.
3. If both score and time are equal, fewer attempts come first.

## Object-Oriented Design

The project is divided into separate modules, each with a specific responsibility.

- **Card:** Represents an individual card and manages its state.
- **Board:** Creates, shuffles, and provides access to cards.
- **Game:** Handles the core game rules, card selection, matching, and timer.
- **ScoreManager:** Calculates the final score.
- **ScoreRepository:** Saves and loads results using JSON.
- **Leaderboard:** Filters and ranks saved results.
- **GameController:** Coordinates the game, scoring, persistence, and leaderboard.
- **GUI screens:** Handle user interaction and display the application.

This separation keeps the game logic independent from the graphical interface.

## Screenshots

### Main Menu
![Main Menu](docs/screenshots/main_menu.png)

### New Game
![Setup Screen](docs/screenshots/setup_screen.png)

### Gameplay
![Gameplay](docs/screenshots/gameplay.png)

### Results
![Results Screen](docs/screenshots/results_screen.png)

### Leaderboard
![Leaderboard](docs/screenshots/leaderboard.png)

### Instructions
![Instructions](docs/screenshots/instructions.png)

## Testing

The project was tested across its main components, including:

- Card state transitions.
- Board generation and card distribution.
- Game initialization and completion.
- Matching and mismatching cards.
- Prevention of invalid card selections.
- Timer behavior.
- Score calculation and validation.
- JSON saving, loading, and corrupted-file handling.
- Leaderboard sorting and tie-breaking.
- Game controller integration.
- Full application navigation and persistence.

## Author
- Ahmed Samy

Developed as a Python Programming course Final Project for the Information Technology Institute (ITI).