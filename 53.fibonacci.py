# fibonacci series
# 0 1 1 2 3 5 8 13 21 34

# 1 ---> 0
# 2 ---> 0 1
#  3 ---> 0 1 1

# How to print with spaces in one line
# for i in range(1, 11):
#     print(i, end = " ") or end = ","

def fibonacci_seq(n):
    a,b = 0,1
    if n==1:
        print(a)
    elif n==2:
        print(a, b)
    else:
        print(a,b, end = " ")
        for i in range(n-2):
            sum = a+b
            a = b
            b = sum
            print(b , end =" ")
print(fibonacci_seq(2))
