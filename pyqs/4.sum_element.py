def mid_element(array,size):
    count = 0
    array = list(array)
    for i in range(size-2):
        # for i in range(len(array) - 2): 
        if array[i]+array[i+2]==array[i+1]:
            count+=1
    return count

print(mid_element({1,2,1,3,5,2,4,2},8))
print(mid_element({3,1,5,4,3,6,3},7))