# ask user for name
# example - Harshit Vashisth
# print count of each word
# output :
    # H : 1
    # a : 2
    # r : 1
    # s : 3
    # h : 3
    # i : 2
    # t : 2
    #   : 1
    # V : 1 

name = input("Enter your name: ")
# ex. harshit vashisth

# harshit , len-1 = 7 - 1 = 6 (as i starting from 0)
# name.count("h") --> name.count(name[0]) = 2
# name.count("a") --> name.count(name[1]) = 1
# name.count("r") --> name.count(name[2]) = 1
# name.count("s") --> name.count(name[3]) = 1
# name.count("h") --> name.count(name[4]) = 2 this should not print again
# name.count("i") --> name.count(name[5]) = 1
# name.count("t") --> name.count(name[6]) = 1

# this 0 to 6 will be value of i hence i = 0 at start

i = 0

temp_var = ""
while i<len(name):
    if name[i] not in temp_var:
        temp_var = temp_var + name[i] # temp_var += name[i]
        print(f"{name[i]} : {name.count(name[i])}")
    i = i + 1


