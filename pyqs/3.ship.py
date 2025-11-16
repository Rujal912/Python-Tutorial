def group(n, a):
    odd = 0
    even = 0
    for i in a:
        if i%2==0:
            even = even + 1
        else:
            odd = odd+1
    return(min(even,odd))
# the min function is used because of the constraint that both groups must be of the same length.
print(group(4,{5,2,3,6}))
print(group(3,{1,2,1}))