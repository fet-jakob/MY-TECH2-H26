l = [1,2]

print(int(4.8))

 first = ''
    last = ''
    year = ''
    
    for i in range(0,len(students)):
        for n in range(0,3):
            for a in range(0,3):
                if n == 0:
                    first += students[i][n][a]
                elif n == 1:
                    last += students[i][n][a]
                elif n == 2:
                    year += (str(students[i][n][-2]) + str(students[i][n][-1]))
        
        password = first + last + year
        print(password)