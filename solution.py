import random

def draw(suits, face_cards, num_cards):
    suits = ["clubs", "spades", "Hearts", "Diamonds"]
    face_cards = ["jack", "queen", "king", "Ace"]
    num_cards = [2, 3, 4, 5, 6, 7, 8, 9, 10]
    # Draw a random card by choosing a suit and then a card value
    suit = random.choice(suits)
    card = random.choice(num_cards + face_cards)
    print(f"{suit} {card}")

draw()
