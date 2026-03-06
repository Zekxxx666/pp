import random
b = 1

while b == 1:
    for _ in range(10):
        print("-", end= "")
    print("Игра (Уградайка)", end= "")
    for _ in range(10):
        print("-", end= "")
    print()

    pc_number = random.randint(100, 999)
    pc_number_1 = pc_number
    reversed_number = 0
    player_number = 0
        

    i = 100
    while i > 0.1:
        reversed_number += (pc_number % 10) * i
        pc_number = pc_number // 10
        i = i / 10
    
    if reversed_number < 100:
        vision_number = 0
    else:
        vision_number = reversed_number // 100

    print(f"первое число перевёрнутого числа = {vision_number} угадай начальное число")

    while player_number != pc_number_1:
        player_number = int(input("введите число для того что-бы угадать:"))

        if player_number == 777:
            print(f"ответ {pc_number_1} Только тсс")

        if player_number > 999 or player_number < 100:
            print("загаданное число трёхзначное")
    print("вы победили!!!")

    leave_play = input("вы хотите выйти? (y/n):")

    if leave_play == "y":
        break