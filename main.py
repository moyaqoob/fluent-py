import collections

Card = collections.namedtuple("Card", ["rank", "suit"])


class FlashDeck:
    ranks = [str(n) for n in range(2, 11)] + list("JQKA")
    suits = "spades diamonds clubs hearts".split()

    def __init__(self):
        self._cards = [Card(rank, suit) for suit in self.suits for rank in self.ranks]

    def __len__(self):
        return len(self._cards)

    def __getitem__(self, position):
        return self._cards[position]


deck = FlashDeck()

ray ='ada lovelace'
age = 23
message = "Happy " + str(age) + "rd Birthday!"
print(message)

class Cordinate:
    lat:int
    lng:int

    def __str__(self):
        ns = 'E' if self.lat>0 else 'W'
        we = 'N' if self.lng>0 else 'S'

        return f'{abs(self.lat):.1f}°{ns}, {abs(self.lng):.1f}°{we}'


cord = Cordinate()
cord.lng = 3.4
cord.lat=2.1
print(cord)
