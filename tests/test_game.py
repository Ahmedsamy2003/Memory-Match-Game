from game.game import Game, GameStatus
from game.card import CardState
import time

# Test Easy game
game = Game("Ahmed", "Easy")

assert game.player_name == "Ahmed"
assert game.difficulty == "Easy"
assert game.attempts == 0
assert game.matched_pairs == 0
assert game.status == GameStatus.NOT_STARTED

assert len(game.board.get_cards()) == 12

# Timer should not have started
assert game.get_elapsed_time() == 0

# Test Medium game
medium_game = Game("Ahmed", "Medium")
assert len(medium_game.board.get_cards()) == 16

# Test Hard game
hard_game = Game("Ahmed", "Hard")
assert len(hard_game.board.get_cards()) == 24

# Test invalid name
try:
    Game("   ", "Easy")
    assert False
except ValueError:
    pass

# Test invalid difficulty
try:
    Game("Ahmed", "Expert")
    assert False
except ValueError:
    pass

print("All Game initialization tests passed!")


# 2nd test: Selecting cards and matching logic -----------------------------------------


game = Game("Ahmed", "Easy")

# Test initial state
assert game.status == GameStatus.NOT_STARTED
assert game.attempts == 0
assert game.matched_pairs == 0
assert game.get_elapsed_time() == 0

# Find two cards with the same value
cards = game.board.get_cards()

first_position = 0
second_position = 0

for i in range(len(cards)):
    for j in range(i + 1, len(cards)):
        if cards[i].value == cards[j].value:
            first_position = i
            second_position = j
            break
    else:
        continue
    break

# Select the first card
result = game.select_card(first_position)

assert result == "first_card"
assert game.status == GameStatus.IN_PROGRESS

# Select its matching card
result = game.select_card(second_position)

assert result == "match"
assert game.attempts == 1
assert game.matched_pairs == 1

# Test invalid selection of an already matched card
assert game.select_card(first_position) == "invalid"

# Test reset
game.reset_game()

assert game.status == GameStatus.NOT_STARTED
assert game.attempts == 0
assert game.matched_pairs == 0
assert game.get_elapsed_time() == 0
assert len(game.board.get_cards()) == 12

# Test invalid name and difficulty
try:
    Game("   ", "Easy")
    assert False
except ValueError:
    pass

try:
    Game("Ahmed", "Expert")
    assert False
except ValueError:
    pass

print("All Game tests passed!")



#3rd Test: mismatched cards -----------------------------------------
game = Game("Ahmed", "Easy")

cards = game.board.get_cards()

first_position = 0
second_position = 0

for i in range(len(cards)):
    for j in range(i + 1, len(cards)):
        if cards[i].value != cards[j].value:
            first_position = i
            second_position = j
            break
    else:
        continue
    break

assert game.select_card(first_position) == "first_card"

result = game.select_card(second_position)

assert result == "mismatch"
assert game.attempts == 1
assert game.matched_pairs == 0

# Both cards should still be revealed
assert cards[first_position].state == CardState.REVEALED
assert cards[second_position].state == CardState.REVEALED

print("Mismatch test passed!")


#4th Test: preventing a third selection -----------------------------------------
third_position = None

for i in range(len(cards)):
    if i != first_position and i != second_position:
        third_position = i
        break

result = game.select_card(third_position)

assert result == "invalid"

# Attempts should not increase
assert game.attempts == 1

# Only two cards should remain selected
assert len(game._selected_cards) == 2

print("Third selection prevention test passed!")


# 5th Test: hiding mismatched cards -----------------------------------------
result = game.hide_unmatched_cards()

assert result is True

# Both cards should now be hidden
assert cards[first_position].state == CardState.HIDDEN
assert cards[second_position].state == CardState.HIDDEN

# Selection list should be empty
assert len(game._selected_cards) == 0

print("Hide mismatched cards test passed!")



# 6th Test: completing the entire game -----------------------------------------
game = Game("Ahmed", "Easy")

cards = game.board.get_cards()

positions = {}

# Group card positions by their values
for i in range(len(cards)):

    value = cards[i].value

    if value not in positions:
        positions[value] = []

    positions[value].append(i)

# Select every matching pair
for value in positions:

    first_position = positions[value][0]
    second_position = positions[value][1]

    game.select_card(first_position)
    result = game.select_card(second_position)

    assert result == "match"

# Check final game statistics
assert game.matched_pairs == 6
assert game.attempts == 6

assert game.is_game_over() is True
assert game.status == GameStatus.COMPLETED
# No selections allowed after completion
assert game.select_card(0) == "invalid"

print("Game completion test passed!")


# 7th Test: timer stopping after completion: -----------------------------------------
game = Game("Ahmed", "Easy")

cards = game.board.get_cards()

positions = {}

for i in range(len(cards)):

    value = cards[i].value

    if value not in positions:
        positions[value] = []

    positions[value].append(i)

# Complete the game
for value in positions:

    first_position = positions[value][0]
    second_position = positions[value][1]

    game.select_card(first_position)
    game.select_card(second_position)

# Record final time
final_time = game.get_elapsed_time()

# Wait briefly
time.sleep(0.2)

# Time should remain unchanged
assert game.get_elapsed_time() == final_time

print("Timer stopping test passed!")