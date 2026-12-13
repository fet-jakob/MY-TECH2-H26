def parse_amount(text):

    """Takes the argument text.
    Returns the number as float or raises a ValueError"""
    #Checking if text can be converted to a float
    try: 
        num = float(text)
    except:
        raise ValueError('Amount must be a number.')
        
    #Checking if text is non-negative if it is a float
    if num < 0:
        raise ValueError('Amount must be non-negative.')
        

    return num

if __name__ == '__main__':
    parse_amount('120.5')
    parse_amount('0')
   # parse_amount('-3')
    #parse_amount('abc')

def summarize(expenses):
    """Takes the dict expenses as argument 
    Returns newdict with the total amount per category"""

    keys = list(expenses.keys()) #Assigning variables
    values = list(expenses.values())
    total = []

    for i in range(len(keys)): #Checking if all jeys are strings
        if type(keys[i]) != str:
            return ('All keys must be strings')

    for i in range(len(values)): #Using parse_amount to convert all amounts to floats or returning a correction to the user
        for n in range(len(values[i])):
            try:
                parse_amount(values[i][n])
            except:
                return 'All values must be amounts '
        total.append(sum(values[i])) #Appending the totals to a new list

    newdict = dict(keys= expenses.keys(), values= total) #Making the new dict
    
    for i in range(len(total)): #Printing the category with the highest amount and the total tounded to 2 desimals
        if total[i] == max(total):
            print(f'The category with the highest total is {keys[i]} with a total of {round(max(total), 2)}')
    
    return newdict #Retruning newdict

#if __name__ == '__main__':
#    print(summarize({'food': [120.0, 80.5], 'rent': [6500.0], 'fun': []}))

#The returning value is a new dictionary, but when printing the keys get printed first then the values. 

def main():
    while True:
        category = input('Category (or "q" to quit):')
        amount = input('Amount:')
        


    