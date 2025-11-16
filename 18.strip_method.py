# removing spaces by left strip and right strip method for left and right side resp
# removing spaces on both side by strip method

name = "       Rujal     "
dots = "............."

print(name + dots)
print(name.lstrip() + dots)
print(name.rstrip() + dots)
print(name.strip() + dots)


name = "       Pat     il     "
dots = "............."

print(name.replace(" ","") + dots) # will replace space with no space






# now go to 17.exercise  and see updated code it will solve the problem
# of having spaces in character and not counting cause it take space in a string
