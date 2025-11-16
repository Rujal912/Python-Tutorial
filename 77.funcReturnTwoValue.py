# function returning two values will always in tuple

def function(int1, int2):
    add = int1 + int2
    multiply = int1 * int2
    return add, multiply

print(function(2,3)) # (5, 6)

# if you want to get separate output

add, multiply = function(2,3)
print(add)       # 5
print(multiply)  # 6


# its not important to write same name as per returned name to store
# you can also store in substract instead add and print it
sub, multiply = function(2,3)
print(sub)      # 5
print(multiply) # 6
