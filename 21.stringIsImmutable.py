# strings are immutable

string = "string"
# string[1] = 'T'    ---> this is not possible
# as string is immutable , we can only print not change 


string.replace('t', 'T')
print(string) # wont replace as give original string
