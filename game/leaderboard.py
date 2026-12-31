class Leaderboard:

    def __init__(self, score_repository):
        self._score_repository = score_repository

    def get_ranked_scores(self):
        scores = self._score_repository.get_all_scores()

        ranked_scores = sorted(
            scores,
            key=lambda score: (
                -score["score"],
                score["time"],
                score["attempts"]
            )
        )

        return ranked_scores

    def get_scores_by_difficulty(self, difficulty):

        if difficulty not in ["Easy", "Medium", "Hard"]:
            raise ValueError("Invalid difficulty.")
        
        ranked_scores = self.get_ranked_scores()

        filtered_scores = []

        for score in ranked_scores:
            if score["difficulty"] == difficulty:
                filtered_scores.append(score)

        return filtered_scores



    