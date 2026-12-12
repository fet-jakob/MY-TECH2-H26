import numpy as np

def fibonacci(n):
    """Checking if n can be converted to an integer and if it is non-negative.
    Scenarios with n== 0:2 with if an elif
    A while loop continues the sequence is n is larger than 2"""
    try:
        int(n)
    except:
        return print('The argument must be a non-negative integer.')

    if n < 0:
        return print('The argument must be a non-negative integer.')

    if n == 0:
        return print([ ])
    sequence = [0,1]
    length = len(sequence)

    if n == 1:
        return print([sequence[0]])
    elif n == 2:
        return print(sequence)

    while length < n:
        nextnum = sequence[-1] + sequence[-2]
        sequence.append(nextnum)
        length += 1

    return print(sequence)


fibonacci() 
