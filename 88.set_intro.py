# set data type
# unordered collection of unique items
# it can print in any order not any specific
# we cant add list or dictionary in set

s = {1,2,3}
# no indexing can use (unordered collection)
# print(s[1]) error

l = [1,2,3,4,5,5,5,6,7,7,8]
# remove duplicate
s2 = set(l)
print(s2) # {1, 2, 3, 4, 5, 6, 7, 8}

# if you want output in list
s2 = list(set(l))
print(s2) # [1, 2, 3, 4, 5, 6, 7, 8]


# add method
s.add(4)
s.add(5)
s.add(4) # wont do any cause already exist
print(s) # {1, 2, 3, 4, 5}

# remove method
s.remove(3)
print(s) # {1, 2, 4, 5}

# s.remove(8) # not exist so error
# to avoid error for element to remove which doesnt exist
# we use discard method 
s.discard(1)
print(s) # {2, 4, 5}

s.discard(8)
print(s) # {2, 4, 5}
# give as it is set

# s.clear()
# print(s) # set()

s1 = s.copy()
print(s1) # {2, 4, 5}

#  we cant add list or dictionary in set
s = {1, 1.0, 2.3, 'string'} # 1 and 1.0 is same so it wont print
print(s) # {'string', 1, 2.3}

s = {1, 1.1, 2.3, 'string'} 
print(s)