def count_greater_adjacent(n,a):
    result = []
    for i in range(n):
        count = 0
        if i == 0:
            if a[1] > a[i]:
                count += 1
            if a[n-1] > a[i]:
                count += 1
        elif i == n-1:
            if a[0] > a[i]:
                count += 1
            if a[n-2] > a[i]:
                count += 1
        else:
            if a[i-1] > a[i]:
                count += 1
            if a[i+1] > a[i]:
                count += 1
        
        result.append(count)

    return result

print(count_greater_adjacent(5,[10,15,12,9,14]))

