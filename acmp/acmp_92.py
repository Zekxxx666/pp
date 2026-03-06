number = int(input())
number_a = 0
yes = True

while yes:
    number_a += 1
    if number_a * 2 + number_a * 4 == number:
        yes = False

print(number_a, number_a * 4, number_a)
