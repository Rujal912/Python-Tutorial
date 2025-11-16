# fromkeys
# d = {'name' : 'unknown', 'age' : 'unknown'}

d = dict.fromkeys(['name', 'age', 'height'], 'unknown')
print(d)
# {'name': 'unknown', 'age': 'unknown', 'height': 'unknown'}


# for string it will print separate string letter
d = dict.fromkeys("abc", 'unknown')
print(d)
# {'a': 'unknown', 'b': 'unknown', 'c': 'unknown'}


d = dict.fromkeys(range(1,11), 'unknown')
print(d)
# {1: 'unknown', 2: 'unknown', 3: 'unknown', 4: 'unknown', 5: 'unknown', 6: 'unknown', 7: 'unknown', 8: 'unknown', 9: 'unknown', 10: 'unknown'}


# values can be list tuples anything
d = dict.fromkeys(['name', 'age'], ['unknown', 'unknown'])
print(d)
# {'name': ['unknown', 'unknown'], 'age': ['unknown', 'unknown']}



# get method (use to handle error when absent key is given)
# in get method it simply give none instead error

d = {'name' : 'Rujal', 'age' : 'unknown'}
print(d['name']) # Rujal
# print(d['names'])  # error

# same by get method
print(d.get('name')) # Rujal
print(d.get('names')) # None (it wont give any error)



if 'name' in d:
    print('present')
else:
    print('absent')

# checking present or not using get method
if d.get('name'):
    print('present')
else:
    print('absent')
    
# if None ---> False ,  else ---> True


# clear dictionary
# d.clear()
# print(d) # {}

# copy paste of dictionary
d1 = d.copy() # creating other dictionary
print(d1) # {'name': 'Rujal', 'age': 'unknown'}




# d1 = d # this is not copy of d ( these are same dictionary)
# you do operation on whatever i.e. d or d1 , changes will be on original dict i.e. d

# print(d1.popitem()) # ('age', 'unknown') --> (popitem removed this one)
# print(d) # {'name': 'Rujal'}  --> hence this only remain

# to check equality
print(d1 is d) # False --> is ask for same dictionary in memory?

print(d1 == d) # True --> check key value pair equality


# if I comment out line 65 i.e. d1 = d , then line 72 will return true