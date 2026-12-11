# import os
# with open("text.txt","w") as f:
#     f.write("hello")
# with open("text.txt","r") as f:
#     print(f.read())
# os.remove("text.txt")

# try:
#     x = 10/0
# except ZeroDivisionError:
#     print("error")
# else:
#     print("success")
# finally:
#     print("cleanup")

# try:
#     x = 10/2
# except ZeroDivisionError:
#     print("error")
# else:
#     print("success")
# finally:
#     print("cleanup")


class InvalidAgeError(Exception):
    pass
def check_age(age):
    if age < 18:
        raise InvalidAgeError("Age must be 18+")
    print("eligible")
check_age(20)