def count_surrounded_digit(s):
    n = len(s)
    total_count = 0
    
    for i in range(n-1):
        if s[i].isalpha() and s[i+1].isdigit():
            j = i+1

            while j<n and s[j].isdigit():
                j+=1

            if j<n and s[j].isalpha():
                total_count += 1
    return total_count

print(count_surrounded_digit("a123d"))
print(count_surrounded_digit("a123d676ggj8"))