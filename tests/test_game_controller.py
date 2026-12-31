
from game.game_controller import GameController
from game.score_repository import ScoreRepository
from game.game import GameStatus

import os


test_file = "test_controller_scores.json"

if os.path.exists(test_file):
    os.remove(test_file)


repository = ScoreRepository(test_file)
controller = GameController(repository)


# Test 1: Controller initialization
assert controller.get_current_game() is None

print("Controller initialization test passed!")


# Test 2: Start a new game
game = controller.start_new_game("Ahmed", "Easy")

assert game.player_name == "Ahmed"
assert game.difficulty == "Easy"
assert controller.get_current_game() is game

print("Start game test passed!")


# Test 3: Reset an unfinished game
controller.select_card(0)

assert game.get_elapsed_time() >= 0

assert controller.reset_game() is True

assert game.attempts == 0
assert game.matched_pairs == 0
assert game.get_elapsed_time() == 0

assert repository.get_all_scores() == []

print("Reset game test passed!")


# Test 4: No game to reset
controller2 = GameController(
    ScoreRepository("test_controller_empty.json")
)

assert controller2.reset_game() is False

print("Empty controller reset test passed!")


print("All basic GameController tests passed!")



# Test 5: Complete a game and save the score

game = controller.start_new_game("Ahmed", "Easy")

# Group card positions by their values
positions = {}

for index, card in enumerate(game.board.get_cards()):

    if card.value not in positions:
        positions[card.value] = []

    positions[card.value].append(index)


# Select every matching pair
for pair_positions in positions.values():

    first_position = pair_positions[0]
    second_position = pair_positions[1]

    controller.select_card(first_position)
    result = controller.select_card(second_position)

    assert result == "match"


# Check game completion
assert game.status == GameStatus.COMPLETED
assert game.matched_pairs == 6
assert game.attempts == 6

print("Game completion test passed!")


# Check score was saved
saved_scores = repository.get_all_scores()

assert len(saved_scores) == 1

saved_score = saved_scores[0]

assert saved_score["player_name"] == "Ahmed"
assert saved_score["difficulty"] == "Easy"
assert saved_score["attempts"] == 6
assert saved_score["score"] >= 0

print("Automatic score saving test passed!")


# Test 6: Prevent duplicate score saving

controller.finish_game()

saved_scores = repository.get_all_scores()

assert len(saved_scores) == 1

print("Duplicate score prevention test passed!")



# Test 7: Starting a new game after completion

new_game = controller.start_new_game("Omar", "Medium")

assert new_game.player_name == "Omar"
assert new_game.difficulty == "Medium"

# Previous result should still exist
saved_scores = repository.get_all_scores()

assert len(saved_scores) == 1
assert saved_scores[0]["player_name"] == "Ahmed"

# New unfinished game should not save a result
assert new_game.status == GameStatus.NOT_STARTED

print("New game after completion test passed!")