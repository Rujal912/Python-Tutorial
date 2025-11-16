# some more methods to add data in our list

# insert method (we can insert by any position than append)
fruits1 = ['mango' ,'orange']
fruits1.insert(1, 'grapes')
print(fruits1) # ['mango', 'grapes', 'orange']

# How to join(concatenate) two list
fruits2 = ['grapes', 'apple']
fruits = fruits1 + fruits2
print(fruits) # ['mango', 'grapes', 'orange', 'grapes', 'apple']

# extend method
fruits1 = ['mango' ,'orange']
fruits2 = ['grapes', 'apple']
fruits1.extend(fruits2)
print(fruits1) # ['mango', 'orange', 'grapes', 'apple']

# difference between extend and append(append add list in list)
fruits1.append(fruits2)
print(fruits1) # ['mango', 'orange', 'grapes', 'apple', ['grapes', 'apple']]  