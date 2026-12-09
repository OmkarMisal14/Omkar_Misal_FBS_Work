# try:
#     print(10//0)

# except Exception as e:
#     print(e)
# finally:
#     print(10//0)
# print("End")

# def add():
#     try:
#         print(10//2)
#         return 5
#     except Exception as e:
#         print(e)
#     finally:
#         print("I am from finally")

# add()

# try:
#     print("try")
#     raise ValueError("Danger")
# except ZeroDivisionError as a :
#     print(a)
# except Exception as e:
#     print(e)
# print("I am good")

try:
    try:
        print(10/0)
    except Exception as e:
        print("Inner Exception")
        print(e)
except Exception as e:
    print("outer EXception")
    print(e)