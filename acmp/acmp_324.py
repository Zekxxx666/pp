all = int(input())
all_2 = all
all_check = 0
i = len(str(all))
j = 10 ** (i - 1)

while all > 0:
    all_check += all % 10 * j
    all = all // 10
    j = j // 10

if all_check == all_2:
    print("YES")
else:
    print("NO")

    