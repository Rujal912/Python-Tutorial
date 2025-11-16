def calculate_dopamine(n, l, r, a):
    dopamine = 0
    maxi = 0
    mini = 0
    for num in a:
        if l <= num <= r:
            dopamine+=1
        else:
            dopamine-=1
        
        maxi = max(maxi, dopamine)
        mini = min(mini, dopamine)

    # return maxi,mini (in bracket answer coming)
    return f"{maxi} {mini}"

print(calculate_dopamine(4, 1, 3, [4,3,2,1]))
print(calculate_dopamine(3,1,4,[9,3,5]))