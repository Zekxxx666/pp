def number():
    for i in range(101, 999, 2):
        score = 0
        for j in range(1, i):
            if i % j == 0:
                score += 1
            if score == 1 and i == j + 1:
                print(i)

number()