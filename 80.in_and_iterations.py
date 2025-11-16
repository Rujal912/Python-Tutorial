# in keyword and iterations in dictionary

user_info = {
    'name' : 'Rizzal',
    'age' : 21,
    'fav_movies' : ['coco', 'animal'],
    'fav_tunes' : ['awakening', 'fairy tale'],
}

# check if key exist in dictionary
if 'name' in user_info:
    print('present') 
else:
    print('not preesent')
# present


# check if value exist in dictionary ( for values use .values() )
if 'Rizzal' in user_info.values():
    print('present')
else:
    print('not preesent')
# present


if 21 in user_info.values(): # 21 in string wont work
    print('present')
else:
    print('not preesent')
# present

if ['coco', 'animal'] in user_info.values():
    print('present')
else:
    print('not preesent')
# present



# loops in dictionaries
# for printing keys in loop
for i in user_info:
    print(i)
# name
# age
# fav_movies
# fav_tunes



# for printing values in loop
for i in user_info.values():
    print(i)

# or # to print values with the help of keys
for i in user_info:
    print(user_info[i])
# Rizzal
# 21
# ['coco', 'animal']
# ['awakening', 'fairy tale']


# values method
user_info_values = user_info.values()
print(user_info_values)
# dict_values(['Rizzal', 21, ['coco', 'animal'], ['awakening', 'fairy tale']])
print(type(user_info_values)) # <class 'dict_values'>


# but these are not lists , you cant add,delete data from dict values
# like list, but you can iterate through dict values


# keys method
user_info_keys = user_info.keys()
print(user_info_keys)
#  dict_keys(['name', 'age', 'fav_movies', 'fav_tunes'])   
print(type(user_info_keys)) #<class 'dict_keys'>



# items method (important)
user_items = user_info.items()
print(user_items)
# dict_items([('name', 'Rizzal'), ('age', 21), ('fav_movies', ['coco', 'animal']), ('fav_tunes', ['awakening', 'fairy tale'])])
print(type(user_items)) # <class 'dict_items'>


# can use anything at place of key and value like i and j
for key, value in user_info.items():
    print(f"key is {key} and value is {value}")
# key is name and value is Rizzal
# key is age and value is 21
# key is fav_movies and value is ['coco', 'animal']
# key is fav_tunes and value is ['awakening', 'fairy tale']

for i in user_info.items():
    print(i) # gives tuples
# ('name', 'Rizzal')
# ('age', 21)
# ('fav_movies', ['coco', 'animal'])
# ('fav_tunes', ['awakening', 'fairy tale'])