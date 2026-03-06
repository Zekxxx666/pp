while True:
    number = int(input("введите четырехзначное число:"))

    digit_1 = number// 1000
    digit_2 = (number // 100) % 10
    digit_3 = (number // 10) % 10
    digit_4 = number % 10

    amount = (digit_4 * 1000) + (digit_3 * 100) + (digit_2 * 10) + digit_1

    if amount == number:
        print(f"число {number} является палиндромом")
    else:
        print(f"число {number} не является палиндромом")