def factorial(number):
    result = 1
    for i in range(1, number):
        result *= i
    return result
print(((2 * factorial(5)) + (3 * factorial(8))) / (factorial(6) + factorial(4)))