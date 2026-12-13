usernames = ['ingber05', 'moli06', 'oerhaa04', 'aasoed03']

def unique_username(base, taken):
    if base not in taken:
        return base

    n = 2

    new = base
    while new in taken:
        new = base
        new = base + str(n)
        n += 1

    return new

if __name__ == '__main__':
    print(unique_username('ingber05', usernames))