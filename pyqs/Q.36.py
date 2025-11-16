def Nth_largest(n,num, a):
    sorted_array = a.sort()

    return a[num-1]

print(Nth_largest(5,3,[11,-1,-4,12,-6]))