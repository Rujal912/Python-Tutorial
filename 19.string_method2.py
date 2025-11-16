# replace() method
# find() method

string = "she is beautiful and she is good dancer as she is also good at cook"
print(string.replace("is","was"))
print(string.replace("is","was", 2)) # first 2 letter will be replaced

# give start position of is
print(string.find("is")) 

# to find from specific position
print(string.find("is", 7))





# to find next "is" position

# 1. get number ex. 4
is_pos1 = string.find("is") 
# 2. to find from is but adding 1 else it give again previous is no i.e. 4
is_pos2 = string.find("is", is_pos1 + 1) 
# print
print(is_pos2)