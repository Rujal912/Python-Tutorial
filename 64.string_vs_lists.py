# lists vs strings

# strings are immutable ( cant change )
# lists are mutable (can change)

s = 'string'

# strings are immutable ( cant change )
# this tell us that we can make new string but cant make change 
s.title()
print(s) # string

t = s.title() # t is new string
print(t) # String



l = ['word1', 'word2', 'word3']
l.pop()
print(l) # ['word1', 'word2']

l = ['word1', 'word2', 'word3']
l.append('word3')
print(l) # ['word1', 'word2', 'word3', 'word3']
