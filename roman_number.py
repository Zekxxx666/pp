roman_map = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}

s = input()

total = 0
prev_value = 0

for char in s[::-1]:
    current_value = roman_map[char]

    if current_value < prev_value:
        total -= current_value
    else:
        total += current_value
    
    prev_value = current_value

print(total)

