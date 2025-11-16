# define a function that take list of strings
# list containing reverse of every string

# NOTE - USE LIST COMPREHENSION because we already did this exercise
# using normal method

# example
# l = ['abc', 'tuv', 'xyz']
# reverse_string(l) ----> ['bac', 'vut', 'zyx']


def reverse_string(l):
    reversed = []
    for name in l:
        reversed.append(name[::-1])
    return reversed

words = ['abc', 'tuv', 'xyz']
print(reverse_string(words))

# by list comprehension (my method)
def reverse_string2(l):
    reversed2 = [i[::-1] for i in l]
    return reversed2

words = ['abc', 'tuv', 'xyz']
print(reverse_string2(words))

# list comprehension (his method)
def reverse_string3(l):
    return [name[::-1] for name in l]
print(reverse_string3(['bac', 'vut', 'zyx']))
