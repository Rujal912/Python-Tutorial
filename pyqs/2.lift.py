def lift(a,b,z): 
    count = 0
    sum = 0
    z = list(z)
    z.sort()
    for weight in z:
        
        if sum + weight <= b:
            sum = sum + weight
            count = count +1
        else:
            break
    return count
    
print(lift(3,9,{5,1,5}))
print(lift(6,8,{4,3,5,1,1,2}))