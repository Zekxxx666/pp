firma = int(input())
zarplata = list(map(int, input().split()))
procenta = list(map(int, input().split()))
result = 0
result_2 = 0
vivod = 0

for i in range(firma):
    result = zarplata[i] * procenta[i]
    if result > result_2:
        result_2 = result
        vivod = i

print(vivod + 1)