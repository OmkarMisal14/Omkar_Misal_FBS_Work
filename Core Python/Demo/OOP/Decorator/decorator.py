def outerFunc(a):
    print("I am in decorator")
    def innerFunc(*ar):
        print("Time Started")
        a(*ar)
        print("Time stopped")
    return innerFunc

@outerFunc
def login():
    print("Login is done")

@outerFunc
def add(a, b):
    print(a+b)

login()
add(1,2)

# Internal functionality of @outerFunc (decorative)
res = outerFunc(login)
res()
res = outerFunc(add)
res(1,3)