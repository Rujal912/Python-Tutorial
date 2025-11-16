# looping in tuples
# tuple with one element
# tuple without parenthesis
# tuple unpacking
# list inside tuple
# some functions that you can use with tuples

mixed = (1, 2, 3, 4.0)

# for loop and tuple
for i in mixed:
    print(i)
# NOTE - You can use for loop too

# tuple with one element
nums = (1,)
words = ('word1',)
print(type(nums)) # <class 'tuple'>
print(type(words)) # <class 'tuple'>

# tuple without parenthesis
guitars = 'yamaha', 'taylor', 'hyundai'
print(type(guitars)) # <class 'tuple'>

# tuple unpacking
guitarists = ( 'Sunny', 'Santyaa', 'Tommy')
guitarists1, guitarists2, guitarists3 = (guitarists)
print(guitarists2) # Santyaa

# list inside tuples ( as lists are mutable you can change, add, or remove elements)
favourites = ('Sunny', ['Santyaa', 'Tommy'])
favourites[1].pop()
print(favourites) # ('Sunny', ['Santyaa'])

# print(favourites[1].append("Rujal")) # None
favourites[1].append("Rujal")
print(favourites) # ('Sunny', ['Santyaa', 'Rujal'])

# min(), max, sum
print(min(mixed)) # 1

print(max(mixed)) # 4.0

print(sum(mixed)) # 10.0
