def greater(a,b,c):
    if a>b and a>c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c

num1 = input("Enter first number: ")
num2 = input("Enter second number: ")
num3 = input("Enter third number: ")
bigger = greater(num1,num2,num3)
print(f"greater no is {bigger}") # or print(greater(100,40,30))

