import math

def segment_length(x1, y1, x2, y2):
    return math.hypot(x2 - x1, y2 - y1)  

cords = list(map(int, input().split()))

x1, y1 = cords[0], cords[1]
x2, y2 = cords[2], cords[3]
x3, y3 = cords[4], cords[5]


perimeter = (segment_length(x1, y1, x2, y2) +
             segment_length(x2, y2, x3, y3) +
             segment_length(x3, y3, x1, y1))

print(f"Периметр треугольника: {perimeter}")
