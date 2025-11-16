def single_digit(n):
    
    while n >= 10:
        sum = 0 # dont write this above while
        for i in str(n):
            sum = sum + int(i)
        n = sum
    return n

print(single_digit(38))
print(single_digit(41))