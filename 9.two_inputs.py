# name = input("enter your name: ")
# age = input("enter your age: ")

# if you want input separated by space
name, age = input("enter your name and age ").split()
print(name)
print(age)

# if you want input separated by comma just change split function
name, age = input("enter your name and age ").split(",")
print(name)
print(age)
