# list comprehension
# with the help of list comprehension we can create of list in one line

# create a list of squares from 1 to 10

square = []
for i in range(1,11):
    square.append(i**2)
print(square)

# or
square2 = [i**2 for i in range(1,11)]
print(square2)
# [1, 4, 9, 16, 25, 36, 49, 64, 81, 100][1, 4, 9, 16, 25, 36, 49, 64, 81, 100]


negative = []
for i in range(1,11):
    negative.append(-i)
print(negative)

# or
new_negative = [-i for i in range(1,11)]
print(new_negative)
# [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10]


names = ["Harshit", "Rujal", "Rohit"]
# new_list = ['H', 'M', 'R']
new_list = []
for name in names:
    new_list.append(name[0])
print(new_list)

# or
new_list2 = [name[0] for name in names]
print(new_list2)
# ['H', 'R', 'R']