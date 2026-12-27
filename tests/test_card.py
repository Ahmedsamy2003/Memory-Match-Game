
from game.card import Card, CardState


card = Card("A")

# Check initial state
assert card.value == "A"
assert card.state == CardState.HIDDEN

# Reveal the card
assert card.reveal() == True
assert card.state == CardState.REVEALED

# Cannot reveal an already revealed card
assert card.reveal() == False

# Hide the card
assert card.hide() == True
assert card.state == CardState.HIDDEN

# Reveal and match the card
card.reveal()
assert card.mark_as_matched() == True
assert card.state == CardState.MATCHED

# Cannot hide a matched card
assert card.hide() == False

print("All Card tests passed!")
