# more about  get, two same keys in dictionaries
user = {'name' : 'Rujal' , 'age' : 21}
print(user.get('name')) # Rujal
print(user.get('names')) # None

# to overwrite this none and get custom output

print(user.get('names', 'not found!')) # not found!

print(user.get('fav', 'not found!')) # not found!

# there should be only one key of same name otherwise next and latest one will overwrite it
user = {'name' : 'Rujal' , 'age' : 21 , 'age' : 34}
print(user) # {'name': 'Rujal', 'age': 34}