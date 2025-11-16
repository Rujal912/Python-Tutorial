# common methods to delete data from list
fruits = ['orange', 'apple', 'pear', 'banana', 'kiwi']

# pop method (will delete last element if not specific given)
# fruits.pop() 
# print(fruits) # ['orange', 'apple', 'pear', 'banana']

# fruits.pop(1) 
# print(fruits) # ['orange', 'pear', 'banana', 'kiwi']

# del operator to delete
# del fruits[1]
# print(fruits)

# remove method
fruits.remove('apple')
print(fruits) # ['orange', 'pear', 'banana', 'kiwi']