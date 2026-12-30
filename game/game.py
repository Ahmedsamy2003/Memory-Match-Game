
from enum import Enum
import time

from game.board import Board
from game.card import CardState


class GameStatus(Enum):
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"


class Game:

    def __init__(self, player_name, difficulty):

        if not player_name.strip():
            raise ValueError("Player name cannot be empty.")

        difficulty = difficulty.capitalize()

        pairs_by_difficulty = {
            "Easy": 6,
            "Medium": 8,
            "Hard": 12
        }

        if difficulty not in pairs_by_difficulty:
            raise ValueError("Invalid difficulty.")

        self._player_name = player_name.strip()
        self._difficulty = difficulty

        pairs = pairs_by_difficulty[difficulty]
        self._board = Board(pairs)

        self._attempts = 0
        self._matched_pairs = 0
        self._selected_cards = []

        self._status = GameStatus.NOT_STARTED

        self._start_time = None
        self._end_time = None


    @property
    def player_name(self):
        return self._player_name

    @property
    def difficulty(self):
        return self._difficulty

    @property
    def attempts(self):
        return self._attempts

    @property
    def matched_pairs(self):
        return self._matched_pairs

    @property
    def status(self):
        return self._status

    @property
    def board(self):
        return self._board



    def get_elapsed_time(self):

        if self._start_time is None:
            return 0

        if self._end_time is not None:
            return self._end_time - self._start_time

        return time.perf_counter() - self._start_time



    def select_card(self, position):

        # Check whether the game is completed
        if self._status == GameStatus.COMPLETED:
            return "invalid"

        # Prevent selecting more cards while two cards are waiting
        if len(self._selected_cards) == 2:
            return "invalid"

        # Check whether the position is valid
        if position < 0 or position >= len(self._board.get_cards()):
            return "invalid"

        card = self._board.get_card(position)

        # Prevent selecting an already revealed or matched card
        if card.state != CardState.HIDDEN:
            return "invalid"

        # Start the timer on the first selection
        if self._start_time is None:
            self._start_time = time.perf_counter()
            self._status = GameStatus.IN_PROGRESS

        # Reveal the selected card
        card.reveal()

        self._selected_cards.append(card)

        # First card selected
        if len(self._selected_cards) == 1:
            return "first_card"

        # Second card selected
        self._attempts += 1

        return self.check_match()



    def check_match(self):

        first_card = self._selected_cards[0]
        second_card = self._selected_cards[1]

        if first_card.value == second_card.value:

            first_card.mark_as_matched()
            second_card.mark_as_matched()

            self._matched_pairs += 1

            self._selected_cards.clear()

            if self.is_game_over():
                self._status = GameStatus.COMPLETED
                self._end_time = time.perf_counter()

            return "match"

        return "mismatch"



    def hide_unmatched_cards(self):

        if len(self._selected_cards) != 2:
            return False

        for card in self._selected_cards:
            card.hide()

        self._selected_cards.clear()

        return True



    def is_game_over(self):
        return self._matched_pairs == self._board.pairs


    def reset_game(self):

        self._board.reset_board()

        self._attempts = 0
        self._matched_pairs = 0
        self._selected_cards.clear()

        self._start_time = None
        self._end_time = None

        self._status = GameStatus.NOT_STARTED
