# sum of n natural numbers
# ask user for natural number(n)
# print total from 1 to n

n = input("Enter number: ")
n = int(n)
total = 0
i = 1
while i<=n:
    total = total + i
    i = i + 1
print(total)