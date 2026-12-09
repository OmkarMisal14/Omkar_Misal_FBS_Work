# s1 = input("Enter string 1: ")
# # s2 = input("Enter string 2: ")
# # print(s1+" "+s2)
try: 
    num = int(input("Enter the number of elements: "))
    li  = [0]*num
    for i in range(num):
        n = int(input(f"Enter number{i} "))
    print(li)
except ValueError as e:
    print("Entered the value other than int")
except Exception as e:
    print("EXception occured: ", e)