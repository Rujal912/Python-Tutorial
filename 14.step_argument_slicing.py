# slicing / selecting sub sequences
# syntax - [start argument : stop argument -1 : step]

print("Harshit"[0:5:2]) #will print Harsh as per 0:5 but by a step of 2 
# o/p - Hrh

print("RujalPatil"[0::2]) # 0th to end of string with step of 2
print("RujalPatil"[5::-1]) # o/p - PlajuR stepping into reverse direcction
print("RujalPatil"[-1::-1]) # o/p - litaPlajuR


# trick to reverse string
print("RujalPatil"[::-1])