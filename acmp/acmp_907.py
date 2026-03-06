all = list(map(int, input().split()))

if all[0] >= all[2] * 2 and all[1] >= all[2] * 2:
    print("YES")
else:
    print("NO")