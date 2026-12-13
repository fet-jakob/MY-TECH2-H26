from days_in_month import days_in_month

def is_valid_date(text):
    """Takes the argument text
    Returns True or False if it is a valid date or not"""

    #Check if the length is 10 and that the separators are dots
    if len(text) != 10 or text[2] !='.' or text[5] !='.': 
        return False
    
    #Check if the rest of text are digits
    if text[:2].isdigit() == False or text[3:5].isdigit() == False or text[6:].isdigit() == False:
        return False
    #Checks if the month is between 1 and 12 using days in month
    if days_in_month(int(text[3:5]),int(text[6:])) == 0:
        return False
    
    #Returns True or False based on the last condition that the day is within the number of days
    #that month using days_in_month
    valid_days = list(range(1,days_in_month(int(text[3:5]),int(text[6:])) + 1))
    return int(text[:2]) in valid_days

if __name__ == '__main__':
    trydates = ['29.02.2024', '29.02.2026', '31.04.2026', '16.12.2026', '1.12.2026', '16/12/2026', 'aa.bb.cccc', '00.12.2026']

    for i in range(len(trydates)):
        print(is_valid_date(trydates[i]))

