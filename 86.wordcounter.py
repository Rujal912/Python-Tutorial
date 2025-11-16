# word counter
# harshit

# earlier we did by taking 
# temp="" and adding letter  which are counted
# But in dictionary there is no need to do this

# d = {'h' : 2, 'a' : 1, 'h' : 2}
# the upcoming h will overwrite previous one 
# cause there is no same keys in dict thats why no need
# print(d) # {'h': 2, 'a': 1}


# we are passing string
def word_counter(s):
    count = {}
    for char in s:
        count[char] = s.count(char)
    return count

print(word_counter('harshit'))
# {'h': 2, 'a': 1, 'r': 1, 's': 1, 'i': 1, 't': 1}