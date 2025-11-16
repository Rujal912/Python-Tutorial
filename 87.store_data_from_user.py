# users = {
#     'name': 'Harshit',
#     'age': 24,
#     'fav_movies': ['coco', 'avengers'],
#     'fav_songs': ['song1', 'song2']
# }

user = {}

name = input('what is ur name : ')
age = input('what is ur age: ')
fav_movies = input('your fav movies sep by comma ').split(',')
fav_songs = input('your fav songs sep by comma ').split(',')

user['name'] = name
user['age']  = age
user['fav_movies'] = fav_movies
user['fav_songs'] = fav_songs

# print(user)
# {'name': 'rujal', 'age': '21', 'fav_movies': ['m1', 'm2', 'm3'], 'fav_songs': ['s1', 's2', 's3']}

# we need in format of dict given in line 1

for key, value in user.items():
    print(f"{key} : {value}")

# name : rujal
# age : 21
# fav_movies : ['m1', 'm2', 'm3']
# fav_songs : ['s1', 's2', 's3']