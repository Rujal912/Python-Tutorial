# if elif else statment

# show ticket pricing
# 1 to 3 (free)
# 4 to 10 (150)
# 11 to 60 (250)
# above 60 (200)

age = input("Enter your age: ")
age = int(age)



if age==0 or age < 0:
    print("you cant watch")
elif 0<age<=3:
    print("Tickets price : Free")
elif 3<age<=10:
    print("Ticket price : 150")
elif 10<age<=60:
    print("Ticket price : 250")
else:
    print("Ticket price : 200")