# Write a program to print the square and the cube of a number by using multithreading.
from threading import Thread

def square(num):
    print("Square of a number", num,"is",num**2)

def cube(num):
    print("Cube of a number", num,"is",num**3)

s1 = Thread(target=square, args=(34,))
s2 = Thread(target=cube, args=(34,))

s1.start()
s2.start()