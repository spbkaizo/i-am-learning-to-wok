"""Build every card PDF from recipes/cards/*.yml. Run: python recipes/src/build_cards.py"""
import card_common

if __name__ == "__main__":
    for c in card_common.load_all():
        print(c.build())
