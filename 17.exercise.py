#take two comma separated inputs from user
# 1.) users name 
# 2.) a single character

# output - 2 print lines
# 1.) users name length
# 2.) count the character that user inputed (bonus: case insensitive count)

name, char = input("Enter your name and character to count  ").split(",")

# print(len(name))
print(f"length of your name is {len(name)}")

# print(name.count(char)) # case sensitive
print(f"character count : {name.upper().count(char.upper())}") # case sensitive


# char.upper()   -   converted character to upper 
# ex. l --->  L

# name.upper()   -   convert name to upper letters
# ex. RujalLL  -->  RUJALLL

# now we can compare

# so that if char  will be L then all letters already converted to upper L so all will be counted

# logic 
# name.upper().count()           counting from name.upper\
# name.upper().count(char.upper) counting what i.e. char.upper
# place this function in placeholder(curly bracket)







# updated code
# " Rujal  " -------> "Rujal" ----------> "RUJAL"
# "  u  "    ------->   "u"   ----------> "U"  
# step 1
# name.strip().upper().count()
# step 2
# char.strip().upper()
# step 3 --> put step 2's character in step 1 to count
# name.strip().upper().count(char.strip().upper())



name, char = input("Enter your name and character to count  ").split(",")

print(f"length of your name is {len(name.strip())}") # we first remove space by strip and then find length
print(f"character count : {name.strip().upper().count(char.strip().upper())}") # case sensitive


# print(name.strip().upper().count(char.strip().upper()))