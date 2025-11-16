def last_char(name):
    return name[-1]

print(last_char("Rujal"))



# def odd_even(num):
#     if num%2 == 0:
#         return "even"
#     else:
#         return "odd"
    

def odd_even(num):
    if num%2 == 0:
        return "even" # if even it will return and wont proceed next line
    return "odd"
    

print(odd_even(12))

def is_even(num):
    if num%2 == 0:
        return True
    return False
print(is_even(14))

# another pythonic way to do
def is_even(num):
    return num%2 == 0

print(is_even(9)) # False

# without input functiom
def song():
    return "happy birthday song"
print(song())