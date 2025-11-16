def user_info(first_name, last_name, age):
    print(f"Your first name is {first_name}")
    print(f"Your last name is {last_name}")
    print(f"Your age is {age}")

user_info("Rujal", "Patil", 24)
# op -
# Your first name is Rujal
# Your last name is Patil
# Your age is 24

# user_info("Rujal", "Patil") error



# but for , age is default
def user_info(first_name, last_name, age=23):
    print(f"Your first name is {first_name}")
    print(f"Your last name is {last_name}")
    print(f"Your age is {age}")

user_info("Rujal", "Patil")
# Your first name is Rujal
# Your last name is Patil
# Your age is 23

user_info("Rujal", "Patil", 52) #after explicitly adding age this will overwrite default one
# Your first name is Rujal
# Your last name is Patil
# Your age is 52

def user_info(first_name, last_name = "unknown", age = None):
    print(f"Your first name is {first_name}")
    print(f"Your last name is {last_name}")
    print(f"Your age is {age}")
user_info("Rujal")
# Your first name is Rujal
# Your last name is unknown
# Your age is None


# error - we can only set default paramter at last only, here that one is unknown
# def user_info(first_name, last_name = "unknown", age):
#     print(f"Your first name is {first_name}")
#     print(f"Your last name is {last_name}")
#     print(f"Your age is {age}")
# user_info("Rujal",24)
# o/p= error


def user_info(first_name="unknown", last_name = "unknown", age = None):
    print(f"Your first name is {first_name}")
    print(f"Your last name is {last_name}")
    print(f"Your age is {age}")
user_info()
# Your first name is unknown
# Your last name is unknown
# Your age is None
