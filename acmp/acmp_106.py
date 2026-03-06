money = int(input())
side_0 = 0
side_1 = 0

for _ in range(money):
    side = int(input())
    if side == 1:
        side_1 += 1
    else:
        side_0 += 1

if side_0  > side_1:
    print(side_1)
else:
    print(side_0)