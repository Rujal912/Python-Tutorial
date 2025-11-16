user_info = {
    'name' : 'Rizzal',
    'age' : 21,
    'fav_movies' : ['coco', 'animal'],
    'fav_tunes' : ['awakening', 'fairy tale'],
}

more_info = {'State' : 'haryana', 'hobbies' : ['coding','reading', 'guitar']}

user_info.update(more_info)
print(user_info)
# {'name': 'Rizzal', 'age': 21, 'fav_movies': ['coco', 'animal'], 'fav_tunes': ['awakening', 'fairy tale'], 'State': 'haryana', 'hobbies': ['coding', 'reading', 'guitar']}

# if you add same key as name again then it will update previous name

# user_info.update({}) # if we write empty dictionary in that
# data will remain same it wont change anything
