try: 
    n1 = int(input("Enter n1: "))
    n2 = int(input("Enter n2: "))
    print(n1//n2)
# Note: here ZeroDivisionError and ValueError classes are specialized exception from Exception class
# Note: here Exception class is generalized exception.
except ZeroDivisionError as z: 
    print("This is from zeroDivision", z)
except ValueError as v: 
    print("This is from value Error" , v)
except Exception as e:
    print("This is from exception class: ", e)
else:
    print("There is no exception in  your program!")
finally:
    print("This is finnaly block...")
    import sys
    sys.exit()
    print("This is java")
    print("This is python")