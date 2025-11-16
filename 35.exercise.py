# problem
# ask user to input a number containing more than one digit
# example - 1256
# calculate 1+2+5+6 and print

# algorithm - (method to solve in human language)
# ask input in string, i.e. dont change string in int
# example - "1256"
# pick string character one by one and change to int
# int(example[0]) + int(example[1]) .... go uptp len(string)-1 cause indexing start with 0


number = input("Enter the multidigit no: ")
total = 0
i = 0
while i<len(number):   #or i<=len(number)-1
    total = total + int(number[i])
    i = i+1
print(total)