# add and delete data
user_info = {
    'name' : 'Rizzal',
    'age' : 21,
    'fav_movies' : ['coco', 'animal'],
    'fav_tunes' : ['awakening', 'fairy tale'],
}

# how to add data
user_info['fav_songs'] = ['song1', 'song2']
print(user_info)
# {'name': 'Rizzal', 'age': 21, 'fav_movies': ['coco', 'animal'], 'fav_tunes': ['awakening', 'fairy tale'], 'fav_songs': ['song1', 'song2']}


# pop method (must pass atleast one argument) will return value of key
popped_item = user_info.pop('fav_tunes')
print(f"popped item is {popped_item}") #popped item is ['awakening', 'fairy tale']
print(user_info) 
# {'name': 'Rizzal', 'age': 21, 'fav_movies': ['coco', 'animal'], 'fav_songs': ['song1', 'song2']}
print(type(popped_item)) # <class 'list'> (as fav_tunes was in list)






user_info = {
    'name' : 'Rizzal',
    'age' : 21,
    'fav_movies' : ['coco', 'animal'],
    'fav_tunes' : ['awakening', 'fairy tale'],
}
# popitems  (will remove last item , previous version was removing randomly )
popped_item = user_info.popitem()
print(user_info)
# {'name': 'Rizzal', 'age': 21, 'fav_movies': ['coco', 'animal']}

print(popped_item) # its output always in tuple
# ('fav_tunes', ['awakening', 'fairy tale'])

print(type(popped_item)) # <class 'tuple'>  

# The .popitem() method on a dictionary will always return a tuple containing the key-value pair it removed.

# how to add data
user_info['fav_songs'] = 21
print(user_info)
# {'name': 'Rizzal', 'age': 21, 'fav_movies': ['coco', 'animal'], 'fav_songs': 21}