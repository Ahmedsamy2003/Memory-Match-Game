
from game.board import Board
from game.card import Card


board = Board(6)

cards = board.get_cards()

# Check total number of cards
assert len(cards) == 12

# Check that every item is a Card object
assert all(isinstance(card, Card) for card in cards)

# Check that every value appears exactly twice
for value in "ABCDEF":
    count = 0

    for card in cards:
        if card.value == value:
            count += 1

    assert count == 2

# Check card access
assert isinstance(board.get_card(0), Card)

print("All Board tests passed!")
