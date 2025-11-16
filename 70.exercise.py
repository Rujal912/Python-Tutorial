# define a function that take list of words as argument and
# return list with reverse of every element in that list

# example
# ['abc', 'tuv', 'xyz'] ---> ['cba', 'vut', 'zyx']


def reverse_elements(l):
    elements = []
    for i in l: # cause we nned first element to reverse
        elements.append(i[::-1])
    return elements

words = ['abc', 'tuv', 'xyz']
print(reverse_elements(words))
# ['cba', 'vut', 'zyx']

