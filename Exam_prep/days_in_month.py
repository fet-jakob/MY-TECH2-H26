from leap_year import is_leap_year

def days_in_month(month, year):
    """Takes the arguments month and year as integers
    Defining the months with 31 and 30 days and using membership test for the months exept february
    For february it checks it is is a leap year and returns 28 or 29 depending on that."""
    days31 = [1,3,5,7,8,10,12]
    days30 = [4,6,9,11]
    if 1 <= month <= 12:
        if month in days31:
            return 31
        elif month in days30:
            return 30
        elif month == 2 and is_leap_year(year):
            return 29
        return 28

    return 0

if __name__ == '__main__':
    print(days_in_month(2, 2024))
    print(days_in_month(2, 2026))
    print(days_in_month(4, 2026))
    print(days_in_month(13, 2024))