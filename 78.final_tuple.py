nums = tuple(range(1,11))
print(nums) # (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

print(type(nums)) # <class 'tuple'>




# just add list in front of tuple to convert it into lists
nums = list(tuple(range(1,11)))
print(nums) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# or
nums = list((1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
print(nums) # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(type(nums)) # <class 'list'>




# we can convert tuple to string by adding str (look same but trust me its in string)
nums = str((1, 2, 3, 4, 5, 6, 7, 8, 9, 10))
print(nums) # (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

print(type(nums)) # <class 'str'>