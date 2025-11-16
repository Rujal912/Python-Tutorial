# define a function which will take list as input conntaining numbers as input
# and return list containing square of every elements

# example
# numbers = [1,2,3,4]
# square_list(numbers) ---> return ----> [1,2,9,16]


def square_list(l):
    square = []
    for i in l:
        square.append(i*i) # or (i**2)
    return(square)


numbers = list(range(1, 11))

print(square_list(numbers))




# avoid writing word list str as it is predefined word in python