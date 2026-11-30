<<<<<<< HEAD
print("\nProblem6\n")

def is_leap_year(year):
    """Divisible by 4, except centuries, unless divisible by 400"""
    return  (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def days_in_month(month, year):
    """Return the number of days in a month (1-12), or None if invalid."""
    if month < 1 or month > 12:
        return None
    if month == 2:
        return 29 if is_leap_year(year) else 28             #Short if-else
    if month in (4, 6, 9, 11):
        return 30
    return 31

print()
test_years = [1900, 2000, 2024, 2026]
for y in test_years:
    if is_leap_year(y):
        print(y, "is leap year.")
    else: print(y, "is not leap year.")

print()
leap_count = 0
for y in range(2000, 2101):
    if is_leap_year(y):
        leap_count += 1

print("Leap years from 2000 to 2100:", leap_count)
=======
print("\nProblem6\n")

def is_leap_year(year):
    """Divisible by 4, except centuries, unless divisible by 400"""
    return  (year % 4 == 0 and year % 100 != 0) or year % 400 == 0

def days_in_month(month, year):
    """Return the number of days in a month (1-12), or None if invalid."""
    if month < 1 or month > 12:
        return None
    if month == 2:
        return 29 if is_leap_year(year) else 28             #Short if-else
    if month in (4, 6, 9, 11):
        return 30
    return 31

print()
test_years = [1900, 2000, 2024, 2026]
for y in test_years:
    if is_leap_year(y):
        print(y, "is leap year.")
    else: print(y, "is not leap year.")

print()
leap_count = 0
for y in range(2000, 2101):
    if is_leap_year(y):
        leap_count += 1

print("Leap years from 2000 to 2100:", leap_count)
>>>>>>> 47685c3ed1b75f33a350377b2132fd9a5cb95e00
    