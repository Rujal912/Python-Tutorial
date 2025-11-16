# split method
# convert string to list
user_info = 'Rujal 21'.split() # separated by space
print(user_info)
user_info = 'Rujal,21'.split(',') # separated by comma
print(user_info)

name, age = 'Rujal,21'.split(',')
print(name)
print(age)

name, age = input("enter your name and age: ").split(',')
print(name)
print(age)

# join method
# convert list to string
user_info = ['Babes', '17']
print(','.join(user_info))