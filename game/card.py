
from enum import Enum


class CardState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    MATCHED = "matched"


class Card:

    def __init__(self, value):
        self._value = value
        self._state = CardState.HIDDEN

    @property
    def value(self):
        return self._value

    @property
    def state(self):
        return self._state

    def reveal(self):
        if self._state == CardState.HIDDEN:
            self._state = CardState.REVEALED
            return True

        return False

    def hide(self):
        if self._state == CardState.REVEALED:
            self._state = CardState.HIDDEN
            return True

        return False

    def mark_as_matched(self):
        if self._state == CardState.REVEALED:
            self._state = CardState.MATCHED
            return True

        return False
