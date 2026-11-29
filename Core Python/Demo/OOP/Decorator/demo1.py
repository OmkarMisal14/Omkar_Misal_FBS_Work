# 1. Understand that your function is a object of a function class
a = 10
print(type(a))
def demo():
    print("I am in demo")
print(type(demo))

# 2. we can stored the function in variable
def demo():
    print("I am in demo")
c = demo
demo()
c()

# 3. We can pass the function as an arguement to another function 
def hi():
    print("I am from HI")
def usit(a):
    print(a)
    a()
usit(hi)

# 4. We can return a function from another function 
def outerfunc():
    print("I am from outer function.")
    def innerFunc():
        print("I am from inner function.")
    return innerFunc
res = outerfunc()
res()

# 5. Closure
def outerfunc(a):
    print("I am from outer function.",a)
    def innerFunc():
        print("I am from inner function.",a)
    return innerFunc
res = outerfunc(10)
res()