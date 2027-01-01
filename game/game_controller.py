
from game.game import Game, GameStatus
from game.score_manager import ScoreManager
from game.score_repository import ScoreRepository
from game.leaderboard import Leaderboard


class GameController:

    def __init__(self, score_repository=None):

        self._score_manager = ScoreManager()

        self._last_result = None

        if score_repository is None:
            self._score_repository = ScoreRepository()
        else:
            self._score_repository = score_repository

        self._leaderboard = Leaderboard(self._score_repository)

        self._current_game = None
        self._result_saved = False

    def start_new_game(self, player_name, difficulty):

        self._current_game = Game(player_name, difficulty)
        self._result_saved = False
        self._last_result = None

        return self._current_game

    def get_current_game(self):

        return self._current_game

    def select_card(self, position):

        if self._current_game is None:
            return "invalid"

        result = self._current_game.select_card(position)

        if self._current_game.status == GameStatus.COMPLETED:
            self.finish_game()

        return result

    def finish_game(self):

        if self._current_game is None:
            return None

        if self._current_game.status != GameStatus.COMPLETED:
            return None

        if self._result_saved:
            return None

        score = self._score_manager.calculate_score(self._current_game)

        score_data = {
            "player_name": self._current_game.player_name,
            "difficulty": self._current_game.difficulty,
            "score": score,
            "attempts": self._current_game.attempts,
            "time": round(self._current_game.get_elapsed_time())
        }

        self._score_repository.save_score(score_data)

        self._result_saved = True
        self._last_result = score_data

        return score_data

    
    def get_last_result(self):

        return self._last_result
    
    
    def get_leaderboard(self, difficulty):

        return self._leaderboard.get_scores_by_difficulty(difficulty)

    def reset_game(self):

        if self._current_game is None:
            return False

        self._current_game.reset_game()
        self._result_saved = False

        return True
