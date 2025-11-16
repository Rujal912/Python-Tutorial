# list inside list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]] # 2d list
# 3 items --> 3 list
print(matrix[1])


# to print list that is in list --> use double looping to iterate
for sublist in matrix:
    for i in sublist:
        print(i)
# 1
# 2
# 3
# 4
# 5
# 6
# 7
# 8
# 9

print(matrix[1][1]) # 5

s = "string"
print(type(s)) # <class 'str'>
print(type(matrix)) # <class 'list'>