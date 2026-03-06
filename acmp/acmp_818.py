adapter = int(input())
adapter_enter = list(map(int, input().split()))
adapter_sum = 0

for i in range(adapter):
    adapter_sum += adapter_enter[i]

print(adapter_sum - (adapter - 1))