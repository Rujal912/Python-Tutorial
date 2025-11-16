# ask user a number like 1256
# calculate sume of digits ----> 1 + 2 + 5 + 6


# num = "1256" , length = 4
# int(num[0]) ---> 1
# int(num[1]) ---> 2
# int(num[2]) ---> 5
# int(num[3]) ---> 6
# i---> 0 to 3


number = input("Enter a number")
sum = 0
# 0 to len(number) - 1 
for i in range(len(number)): # for i in range(0, len(number))
    sum = sum + int(number[i])
print(sum)