page = list(map(int, input().split()))
yes = True
page_now = 1

while yes:
    if page[1] - page[0] > 0:
        page[1] -= page[0]
        page_now += 1
    else:
        yes = False

print(page_now, page[1])
    