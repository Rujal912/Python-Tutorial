# dictionaries intro
# Q - why we use dictionaries?
# A - Because of limitations of lists, lists are not enough to represent
# real data.

# Example
user = ['Harshit', 24, ['coco', 'kimi no na wa'], ['awakening', 'fairy tale']]
# this list contains user name, age, fav movies, fav tunes
# you can do this but this is not a good way to do this.


# Q - what are dictionaries
# A - unordered collections of data in key : value pair.


# how to create dictionaries
user = {'name' : 'Harshit', 'age' : 24}
print(user) # {'name': 'Harshit', 'age': 24}
print(type(user)) # <class 'dict'>

# second method to create dictionary
user1 = dict(name = 'Rujal', age  = 21)
print(user1) # {'name': 'Rujal', 'age': 21}

# how to access data from dictionary
# NOTE - There is no indexing because of unordered collection of data
print(user['name']) # Harshit
print(user['age']) # 24

# which type of data a dictionary can store
# anything
# nnumbers, strings, list , dictionary

user_info = {
    'name' : 'Rizzal',
    'age' : 21,
    'fav_movies' : ['coco', 'animal'],
    'fav_tunes' : ['awakening', 'fairy tale'],
}

print(user_info['fav_movies']) # ['coco', 'animal']

# dictionary into dictionary
userss = {
    'user1' : {
        'name' : 'Rizzal',
        'age' : 21,
        'fav_movies' : ['coco', 'animal'],
        'fav_tunes' : ['awakening', 'fairy tale'],
    },

    'user2' : {
        'name' : 'rujal',
        'age' : '32',
    },
}

print(userss['user1'])
# {'name': 'Rizzal', 'age': 21, 'fav_movies': ['coco', 'animal'], 'fav_tunes': ['awakening', 'fairy tale']}

# Prints the name of user1
print(userss['user1']['name']) # Rizzal
# Prints the age of user2
print(userss['user2']['age']) # 32
# Prints the first favorite movie of user1 (indexing is working cause list is there)
print(userss['user1']['fav_movies'][0])




# how to add data to empty dictionary
user_info2 = {}

user_info2['name'] = 'mohit'
user_info2['age'] = 52

print(user_info2) # {'name': 'mohit', 'age': 52}