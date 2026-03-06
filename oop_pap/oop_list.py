from oop import BankCard

class CardsStorage:
    __cards: list[BankCard]
    def __init__(self) -> None:
        self.__cards = []

    def add_new_card(self, card: BankCard) -> None:
        self.__cards.append(card)

    def print_all_card(self) -> None:
        for item in self.__cards:
            print(item)
        