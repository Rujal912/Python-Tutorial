fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi', 'apple', 'banana']


# count
print(fruits.count("banana")) # 2

# sort method(work for both number and string)
fruits.sort()
print(fruits)
# ['apple', 'apple', 'banana', 'banana', 'kiwi', 'orange', 'pear']  

numbers = [3, 5, 1, 9, 10]
numbers.sort()
print(numbers) # [1, 3, 5, 9, 10]


# sorted function (cant sort but can only print sorted one)
print(sorted(numbers))
# [1, 3, 5, 9, 10]

# clear
numbers.clear()
print(numbers) # []

# copy
numbers = [3, 5, 1, 9, 10]
numbers_copy = numbers.copy()
print(numbers_copy) # [3, 5, 1, 9, 10]
