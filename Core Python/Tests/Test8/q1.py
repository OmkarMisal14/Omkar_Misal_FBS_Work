# 1. Create a Python program that defines a list and attempts to access an element at an index provided by the user. Implement exception handling to catch the IndexError if the index provided is out of range and print a suitable error message.
li = [3,67,23,98,46,39,67]
try:
    num = int(input("Enter a number: "))
    print(li[num])
except IndexError as i:
    print("Index Error:", i)
except Exception as e:
    print(e)