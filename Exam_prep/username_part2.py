def to_ascii(name):
    """Takes the argument name, makes it lowercase and 
    loops over REPLACE to replace the old letters with the new
    Returns the new name in lowercase with the replaced letters. """
    REPLACE = {'æ': 'ae', 'ø': 'oe', 'å': 'aa'}
    namelower = name.lower()

    for old, new in REPLACE.items():
            namelower = namelower.replace(old, new)

    return namelower

if __name__ == '__main__':
    print(to_ascii('Ørjan Håland'))