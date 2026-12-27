
# Memory Match Game - Design Decisions

## 1. Application Architecture

The application is divided into:
- GUI Layer
- Game Logic Layer
- Scoring Layer
- Data Persistence Layer

The core game logic operates independently of the GUI.

## 2. Main Classes

- Card: Represents an individual card.
- Board: Generates and manages cards.
- Game: Controls game rules and state.
- ScoreManager: Calculates player scores.
- ScoreRepository: Saves and retrieves results.
- Leaderboard: Ranks completed games.

## 3. Design Decisions

### 3.1 Card State Representation

Options:
- Multiple Boolean attributes.
- A single state variable.

Choice: A single state variable.

Reason: Prevents conflicting card states.

### 3.2 GUI Communication

Options:
- GUI directly modifies game attributes.
- Game methods return results to the GUI.

Choice: Game methods return results to the GUI.

Reason: Maintains separation between game logic and presentation.

### 3.3 Random Shuffle Verification

Options:
- Manual inspection.
- Automated property checks.

Choice: Automated property checks.

Reason: Verifies card counts and pair distribution
without depending on a particular random order.

## 4. Class Relationships

- Game has a Board.
- Board contains Card objects.
- ScoreManager calculates scores.
- ScoreRepository stores completed results.
- Leaderboard retrieves and ranks results.
