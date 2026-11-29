# def fun():
#     print("This is fun")
# def cal(a):
#     a()
# cal(fun)


# def Func1(a):
#     print("Outer func")
#     def innerFunc():
#         print("This is inner function",a)
#     return innerFunc
# a = Func1(10)
# a()


def Decorator(a):
    def wrapper(*ar):
        print("start")
        a(*ar)
        print("stop")
    return wrapper
@Decorator
def multi(a,b):
    print(a*b)



multi(1,2)
# res = Decorator(multi)
# res(2,2)