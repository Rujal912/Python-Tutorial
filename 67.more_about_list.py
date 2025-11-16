# generate lists with range funnction

numbers = list(range(1,11))
print(numbers) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

numbers.pop()
print(numbers) # [1, 2, 3, 4, 5, 6, 7, 8, 9]

popped_item = numbers.pop() # will store popped 9 in this variable
print(popped_item) # 9
print(numbers.pop()) # 8 it will also return the value it will pop 
print(popped_item) # 9
print(numbers.pop()) # 7
print(numbers.pop()) # 6

print(numbers) # [1, 2, 3, 4, 5]

# indexing
numbers =  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 5, 7, 8, 1]
print(numbers)
# it will search position of 1 in list
print(numbers.index(1)) # 0

# will start searching from 3rd position for 1 
print(numbers.index(1, 3)) # 10

# will search 1 from 11 to 14
# print(numbers.index(1, 11, 14)) # error 1 is not in list


# pass list to a function

# lets create a list which will store negative values

numbers =  [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def negative_list(list): # passing argument as a list
    negative = []
    for i in list:
        negative.append(-i)
    return negative

print(negative_list(numbers))




