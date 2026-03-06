class BankCard:
    __owner_name: str 
    __card_number: int
    __balance: int

    def __init__(self, owner_name: str, card_numebr: int, balance: int) -> None:
        self.__owner_name = owner_name 
        self.__card_number = card_numebr
        self.__balance = balance

    def get_owner_name(self) -> str:
        return self.__owner_name
    
    def get_card_number(self) -> int:
        return self.__card_number

    def get_balance(self) -> int:
        return self.__balance
    
    def set_balance(self, new_balance: int) -> None:
        if new_balance >= 0 and new_balance <= 50000:
            self.__balance = new_balance
        else:
            print("сумма слишком велика, введите поменьше")



card = BankCard(owner_name="Zyekov Evgeny", card_numebr= 1234567890123456, balance= 100000)

