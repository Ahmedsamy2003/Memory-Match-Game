import os

from game.leaderboard import Leaderboard
from game.score_repository import ScoreRepository


if os.path.exists("test_scores.json"):
    os.remove("test_scores.json")


repository = ScoreRepository("test_scores.json")

repository.save_score({
    "player_name": "Ahmed",
    "difficulty": "Easy",
    "score": 920,
    "attempts": 7,
    "time": 30
})

repository.save_score({
    "player_name": "Ali",
    "difficulty": "Easy",
    "score": 920,
    "attempts": 8,
    "time": 25
})

repository.save_score({
    "player_name": "Omar",
    "difficulty": "Easy",
    "score": 850,
    "attempts": 6,
    "time": 20
})

repository.save_score({
    "player_name": "Mona",
    "difficulty": "Medium",
    "score": 1800,
    "attempts": 10,
    "time": 60
})


leaderboard = Leaderboard(repository)

# Test ranking
ranked_scores = leaderboard.get_ranked_scores()

print(ranked_scores)

assert ranked_scores[0]["player_name"] == "Mona"
assert ranked_scores[1]["player_name"] == "Ali"
assert ranked_scores[2]["player_name"] == "Ahmed"
assert ranked_scores[3]["player_name"] == "Omar"

# Test difficulty filtering
easy_scores = leaderboard.get_scores_by_difficulty("Easy")

assert len(easy_scores) == 3
assert easy_scores[0]["player_name"] == "Ali"

medium_scores = leaderboard.get_scores_by_difficulty("Medium")

assert len(medium_scores) == 1
assert medium_scores[0]["player_name"] == "Mona"

print("All Leaderboard tests passed!")



# Test 1: Higher score comes first
assert ranked_scores[0]["score"] > ranked_scores[1]["score"]

# Test 2: Faster time wins when scores are equal
assert ranked_scores[1]["player_name"] == "Ali"
assert ranked_scores[2]["player_name"] == "Ahmed"

# Test 3: Fewer attempts wins when score and time are equal

repository.save_score({
    "player_name": "Sara",
    "difficulty": "Easy",
    "score": 920,
    "attempts": 6,
    "time": 25
})

repository.save_score({
    "player_name": "Youssef",
    "difficulty": "Easy",
    "score": 920,
    "attempts": 9,
    "time": 25
})

easy_scores = leaderboard.get_scores_by_difficulty("Easy")

assert easy_scores[0]["player_name"] == "Sara"
assert easy_scores[1]["player_name"] == "Ali"

print("All ranking rules passed!")