num = int(input("Enter a number: "))
# print(type(str(num)))
# if len(str(num))!=10:
#     print("not a 10 digit")
# else:
#     print("10 digit")
if str(num)[0] not in "7,8,9":
    print("It should start by 7, 8, 9")
