# data structures
# list ---> this chapter
# ordered collection of times

# you can store anything in lists int, float, string

numbers = [1, 2 , 3, 4]
print(numbers) # [1, 2, 3, 4]

words = ["word1", "word2", "word3"]
print(words)
print(words[:2]) # ['word1', 'word2']

mixed = [1, 2, 3, 4, "five", "six", 2.3, None]
print(mixed)
print(mixed[-1]) # None

# can change data by
mixed[1] = "two"
print(mixed) # [1, 'two', 3, 4, 'five', 'six', 2.3, None]
mixed[1:] = "two"
print(mixed)  # [1, 't', 'w', 'o']  if applied to all afterward then string will break
mixed[1:] = ["mango", "orange"]
print(mixed) # [1, 'mango', 'orange']