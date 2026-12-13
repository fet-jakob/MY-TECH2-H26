def is_leap_year(year):
    """Takes the argument year, if it is devisible by 100 we return wether or not it is divisible by 400
    If not we check if its divisible by 4
    returns true or false. """
    if year % 100 == 0:
        return year % 400 == 0
    return year % 4 == 0

if __name__ == '__main__':
    print(is_leap_year(2024))
    print(is_leap_year(2026))
    print(is_leap_year(1900))
    print(is_leap_year(2000))