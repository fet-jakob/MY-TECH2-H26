#This file is to write code and print it into the claude artifact
# Students who need a username: (first name, last name, birth year)
students = [
    ('Ingrid', 'Berg', 2005),
    ('Mo', 'Li', 2006),
    ('Ørjan', 'Håland', 2004),
    ('Ingrid', 'Bergstrøm', 2005),
    ('Åse', 'Ødegård', 2003),
]

# Norwegian letters and what replaces them in a username
REPLACE = {'æ': 'ae', 'ø': 'oe', 'å': 'aa'}

#print(students[0][0][0])

def make_username(first, last, year):
    """Takes arguments first name, last name and year of birth.
    Defines firstpart and secondpart as the first 3 entries of the first and last name
    If the name has less than 3 letters all letters are included
    converts the year to a string and picks out the last two numbers.
    Lastly puts them all together and makes it lowercase
    Returns username"""
    try:
        firstpart = first[len(first)]
        secondpart = last[len(last)]
    except:
        print(ValueError)
    
    firstpart = first[:3]
    secondpart = last[:3]

    stringyear = str(year)
    lastpart = stringyear[-2] + stringyear[-1] 

    username = (firstpart+secondpart+lastpart).lower()

    return username

if __name__ == '__main__':
    print(make_username('Mo', 'Li', 2006))
    print(make_username('Ingrid', 'Berg', 2005))



            



