year = int(input())

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    year = str(year)
    year = "0" * (4 - len(year)) + year
    print(f"12/09/{year}")
else:
    year = str(year)
    year = "0" * (4 - len(year)) + year
    print(f"13/09/{year}")