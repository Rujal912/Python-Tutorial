# define a function which will take list as a argument and this function 
# will return a reversed list

# examples
# [1,2,3,4] ---> [4,3,2,1]
# ['word1', 'word2'] ---> ['word2', 'word1']

# Note you simply do this with reverse method or [::-1]

# 1st method
# def reverse_list(my_list):
#     my_list.reverse()  # modifies the list directly
#     return my_list

# # Example usage:
# print(reverse_list([1, 2, 3, 4]))
# print(reverse_list(['word1', 'word2']))


# 2nd method
# def reverse_list(my_list):
#     return my_list[::-1]

# # Example usage:
# print(reverse_list([1, 2, 3, 4]))      # Output: [4, 3, 2, 1]
# print(reverse_list(['word1', 'word2']))  # Output: ['word2', 'word1']



# but try to do with append and pop method

def reverse_list(my_list):
    l = []
    while  my_list:# This is True as long as the list is not empty or while len(my_list) > 0
        popped_one = my_list.pop()
        l.append(popped_one)
    return l

print(reverse_list([1, 2, 3, 4]))      # Output: [4, 3, 2, 1]

print(reverse_list(['word1', 'word2']))



# using for loop

def reverse_list(my_list):
    l = []
    for i in range(len(my_list)): # or (1, len(l)+1)
        popped_one = my_list.pop()
        l.append(popped_one)
    return l

print(reverse_list([1, 2, 3, 4]))     
print(reverse_list(['word1', 'word2']))

