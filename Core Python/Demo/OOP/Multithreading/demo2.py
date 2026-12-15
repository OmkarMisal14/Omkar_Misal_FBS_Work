from time import sleep
from threading import Thread

# def fun1():
#     for i in range(5):
#         print("I am from function1")
#         sleep(1)
# def fun2():
#     for i in range(5):
#         print("I am from function2")
#         sleep(1)

# t1 = Thread(target=fun1)
# t2 = Thread(target=fun2)

# t1.start()
# t2.start()


class demo2:
    def fun1(self):
        for i in range(5):
            print("I am from function1")
            sleep(1)
    def fun2(self, name):
        for i in range(5):
            print("I am from function2", name)
            sleep(1)
d1= demo2()
t1 = Thread(target=d1.fun1)
t2 = Thread(target=d1.fun2, args=("Suraj",))

t1.start()
t2.start()