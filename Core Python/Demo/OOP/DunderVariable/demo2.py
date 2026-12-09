import demo1
def fun2():
    print("I am from demo2")
    print(__name__)
demo1.fun1()
if __name__ == "__main__":
    fun2()