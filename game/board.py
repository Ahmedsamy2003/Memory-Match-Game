import random

from game.card import Card


class Board:

    def __init__(self, pairs):
        self._pairs = pairs
        self._cards = []

        self.reset_board()

    @property
    def pairs(self):
        return self._pairs

    def generate_cards(self):
        self._cards = []

        for i in range(self._pairs):
            value = chr(65 + i)

            self._cards.append(Card(value))
            self._cards.append(Card(value))

    def shuffle_cards(self):
        random.shuffle(self._cards)

    def get_card(self, position):
        return self._cards[position]

    def reset_board(self):
        self.generate_cards()
        self.shuffle_cards()

    def get_cards(self):
        return self._cards
