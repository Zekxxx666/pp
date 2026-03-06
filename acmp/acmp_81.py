count = int(input())
arbuz = list(map(int, input().split()))
arbuz.sort()
print(arbuz[0], arbuz[-1])