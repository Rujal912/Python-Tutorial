# Watch Coco
# Ask users name and age
# if users name start with ('a' or 'A') and is above 10 then
# Print 'You can watch movie'
# ELse print 'sorry, you cannot watch coco'

user_name = input("Enter your name : ")
user_age = input("Enter your age please : ")

user_age = int(user_age)

if user_age >= 10 and (user_name[0] == "a" or user_name[0] == "A"):
    print("You can watch movie")
else:
    print("sorry, you cannot watch coco")