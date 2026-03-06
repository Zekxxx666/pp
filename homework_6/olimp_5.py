while True:
    year = int(input("введите код в котором хотите найти день программиста:"))

    if year % 4 == 0 and year % 100 != 0:
        print(f"13/09/{year}")
    else:
        print(f"12/09/{year}")