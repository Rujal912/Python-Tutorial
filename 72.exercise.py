# common elements finder function
# define a function which take 2 lists as input and return a list
# which contains common elements of both lists

# example
# input ---> [1,2,5,8], [1,2,7,6]
# output ---> [1,2]


# my logic doing fine
def common_element(list1, list2):
    commons = []
    for i in list1:
        for j in list2:
            if i == j:
                commons.append(i)
    return commons

print(common_element([1,2,5,8], [1,2,7,6,8]))


# his logic
def common_element(l1, l2):
    commons = []
    for i in l1:
        if i in l2:
            commons.append(i)
    return commons

print(common_element([1,2,5,8], [1,2,7,6,8]))
