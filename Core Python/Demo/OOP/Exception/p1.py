from userDef import AgeErr
try:
    age = int(input("Enter you age: "))
    if age<18:
        raise AgeErr(age)
    else:
        print("You are eligible to marriage.")
except AgeErr as a :
    print(a)
except Exception as e:
    print(e)