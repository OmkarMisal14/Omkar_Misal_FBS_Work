# 2. Write a Python program that defines a custom exception class called CustomError. Implement exception handling to raise custom exception when user enters a negative number and handle it appropriately
from customeError import CustomeError
try:
    num = int(input("Enter a number: "))
    if num<0:
        raise CustomeError(num)
    else:
        print(f"the number {num} is an positive value")
except CustomeError as a:
    print(a)
except Exception as e:
    print(e)