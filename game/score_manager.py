
from game.game import Game, GameStatus


class ScoreManager:

    BASE_SCORES = {
        "Easy": 1000,
        "Medium": 2000,
        "Hard": 3000
    }

    ATTEMPT_PENALTY = 50
    TIME_PENALTY = 2
    MAX_PENALTY = 999

    def calculate_score(self, game):

        if game.status != GameStatus.COMPLETED:
            raise ValueError("Cannot calculate score for an incomplete game.")

        base_score = self.BASE_SCORES[game.difficulty]

        extra_attempts = game.attempts - game.board.pairs

        attempt_penalty = extra_attempts * self.ATTEMPT_PENALTY

        elapsed_time = round(game.get_elapsed_time())

        time_penalty = elapsed_time * self.TIME_PENALTY

        total_penalty = attempt_penalty + time_penalty

        final_penalty = min(self.MAX_PENALTY, total_penalty)

        score = base_score - final_penalty

        return score
