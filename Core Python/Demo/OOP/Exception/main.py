try: 
    n1 = int(input("Enter n1: "))
    n2 = int(input("Enter n2: "))
    if n2<=0:
        raise Exception("You are dividing the number using zero")
    else: 
        print(n1//n2)
except Exception as e : 
    print( e)