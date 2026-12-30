from game.game import Game, GameStatus
from game.score_manager import ScoreManager


score_manager = ScoreManager()


# Test 1: Perfect Easy game
game = Game("Ahmed", "Easy")

game._attempts = 6
game._matched_pairs = 6
game._status = GameStatus.COMPLETED
game._start_time = 100
game._end_time = 120

assert score_manager.calculate_score(game) == 960

print("Perfect Easy score test passed!")


# Test 2: Medium game with extra attempts
game = Game("Ahmed", "Medium")

game._attempts = 12
game._matched_pairs = 8
game._status = GameStatus.COMPLETED
game._start_time = 100
game._end_time = 190

assert score_manager.calculate_score(game) == 1620

print("Medium score test passed!")


# Test 3: Hard game with maximum penalty
game = Game("Ahmed", "Hard")

game._attempts = 30
game._matched_pairs = 12
game._status = GameStatus.COMPLETED
game._start_time = 100
game._end_time = 300

assert score_manager.calculate_score(game) == 2001

print("Maximum penalty test passed!")


# Test 4: Incomplete game should not receive a score
game = Game("Ahmed", "Easy")

try:
    score_manager.calculate_score(game)
    assert False, "Expected ValueError"
except ValueError:
    pass

print("Incomplete game test passed!")


# Test 5: Minimum Easy score test
game = Game("Ahmed", "Easy")

game._attempts = 100
game._matched_pairs = 6
game._status = GameStatus.COMPLETED
game._start_time = 100
game._end_time = 10000

assert score_manager.calculate_score(game) == 1

print("Minimum score test passed!")

# test 6: perfect hard game
game = Game("Ahmed", "Hard")

game._attempts = 12
game._matched_pairs = 12
game._status = GameStatus.COMPLETED
game._start_time = 100
game._end_time = 150

assert score_manager.calculate_score(game) == 2900

print("Perfect Hard score test passed!")