from dataclasses import dataclass

ID = 0

@dataclass
class MobilePhone:
    id: int
    stamp: str
    model: str
    weight: int
    Screen_diagonal: float
    Storage_tank_capacity: int
    Condition: str
    price: int
    Quantity_in_stock: int

phones = []


def add_mobile(phones, phone):
    global ID

    ID += 1

    phone.id = ID

    phones.append(phone)

def input_mobile_info():
    print("введите данные телефона")

    brand = input("марку: ")
    model = input("модель: ")
    weight = int(input("вес: "))
    screen_diagonal = float(input("диагональ экрана: "))
    battery = int(input("ёмкость акумулятора: "))
    status = input("статус (подержанный, новый): ")
    price = int(input("цену: "))
    amount = int(input("количество на складе: "))

    return MobilePhone(
        0, brand, model, weight, screen_diagonal, battery, status, price, amount
    )

def print_phone(phones):
    print(
        f"{'ИД':<10}{'Марка':<15}{'Модель':<16}{'Вес':<10}{'Диаг(inch)':<15}{'Аккум(мАч)':<15}{'Состояние':<15}{'Цена(руб)':<15}{'В наличии':<15}"
    )
    for item in phones:
            print(
                f"{item.id:<10}{item.stamp:<15}{item.model:<16}{item.weight:<10}{item.Screen_diagonal:<15}{item.Storage_tank_capacity:<15}{item.Condition:<15}{item.price:<15}{item.Quantity_in_stock:<15}"
                )

def find_phone_index_id(phones, id):
    for i in range(len(phones)):
        if phones[i].id == id:
            return i
    
    return -1

def delete_phones_id(phones, id):
    index = find_phone_index_id(phones, id)

    if index != -1:
        phones[index].pop()
        return phones
    
    return phones

def print_phones_by_id(phones, id):
    index = find_phone_index_id(phones, id)

    if index != -1:
        print(
        f"{'ИД':<10}{'Марка':<15}{'Модель':<16}{'Вес':<10}{'Диаг(inch)':<15}{'Аккум(мАч)':<15}{'Состояние':<15}{'Цена(руб)':<15}{'В наличии':<15}"
        )
        item = index
        print(
            f"{item.id:<10}{item.stamp:<15}{item.model:<16}{item.weight:<10}{item.Screen_diagonal:<15}{item.Storage_tank_capacity:<15}{item.Condition:<15}{item.price:<15}{item.Quantity_in_stock:<15}"
        )

    else:
        print("такого id нет в телефонах")

          
    



phones.append(MobilePhone(1, 2, 2, 2, 2, 2, 2, 2, 2))
phones.append(MobilePhone(2, 2, 2, 2, 2, 2, 2, 2, 2))
print_phone(phones)
delete_phones_id(phones, 0)
print_phone(phones)

    




