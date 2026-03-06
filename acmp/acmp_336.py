flet_1_numb = list(map(int, input().split()))
flet = []

while True:
    flet.append(flet_1_numb[0] % 10)
    flet_1_numb[0] = flet_1_numb[0] // 10
    if flet_1_numb[0] == 0:
        break

min_flat = 0
max_flat = 0
d = 0

for i in range(len(flet)):
    if flet[i] == 1:
        d += 1
    else:
        d -= 1
    
    min_flat = min(min_flat, d)
    max_flat = max(max_flat, d)

result = 1 + max_flat - min_flat

print(result)
