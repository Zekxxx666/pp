number = int(input("введите 3-х значное число:"))

number_1 = number // 100
number_2 = (number // 10) % 10
number_3 = number % 10

print(number_1, number_2, number_3)
print(number_2, number_1, number_3)
print(number_2, number_3, number_1)
print(number_1, number_3, number_2)
print(number_3, number_2, number_1)
print(number_3, number_1, number_2)