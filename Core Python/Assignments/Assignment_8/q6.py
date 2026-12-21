# 6. Write a program to find print the following Fibonacci series using
# functions:
# 1 1 2 3 5 8 n terms
def fibSeries(n):
    a = -1
    b = 1
    while a+b<=n:
        c = a+b
        print(c)
        a = b
        b = c

fibSeries(90)