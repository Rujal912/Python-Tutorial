# compare lists
# == , is

fruits1 = ['orange', 'apple', 'pear']
fruits2 = ['banana', 'kiwi', 'apple', 'banana']
fruits3 = ['orange', 'apple', 'pear']

# == use to check values are same or not
print(fruits1 == fruits3) # True
print(fruits1 == fruits2) # False

# is checks that both list are at same place in memory or not
print(fruits1 is fruits3) # False (though its values are same)
