def remove(s):
    count = 0
    i = 0              # dont do this  
    while i<len(s)-1:   #for i in range(len(s)-1)
        if s[i] == s[i+1]:
            count+=1
        i+=1 # dont
    return count

print(remove('XYXXYXXY'))
print(remove('XYXXYXXYXX'))
print(remove('XXYYXXY'))