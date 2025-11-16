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

# Basic logic
# name = input("Enter your name: ")
# for i in range(0,len(name)-1):
#     print(f"{name[i]} : {name.count(name[i])}")

name = input("Enter your name: ")
temp = ""
for i in range(0,len(name)): #range(len(name))
    if name[i] not in temp:
        temp = temp + name[i]
        print(f"{name[i]} : {name.count(name[i])}")