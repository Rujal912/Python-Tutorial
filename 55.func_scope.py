# scope

# def func():
#     x=7 # local avriable
#     return x

# print(x) # error x is defined only inn scope


x = 5 # global variable

def func():
    x=7 # local variable
    return x

print(func())
print(x)
# 7
# 5


# by declaring global variable inside function we can change value of global variable in that function
x = 5 # global variable

def func():
    global x    # this is how we do it
    x=7 # local variable
    return x

print(func())
print(x)
# 7
# 7


x = 5 # global variable

def func():
    global x    # this is how we do it
    x=7 # local variable
    return x

print(x)
print(func())

# 5    x value will change to 7 only when function is called but here call is done after this print
# 7
