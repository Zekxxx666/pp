most = int(input())
hight_most = list(map(int, input().split()))
f = 0

for i in range(most):
    if hight_most[i] <= 437:
        print(f"Crash {i + 1}")
        f += 1
        break

if f == 0:
    print("No crash")
