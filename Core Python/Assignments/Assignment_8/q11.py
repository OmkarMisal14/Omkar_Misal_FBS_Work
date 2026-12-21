# 11. WAP to check if a given number is Armstrong number or not. For each task create separate functions.
def calLen(num):
    temp = num
    numLen = 0
    while temp>0:
        temp //=10
        numLen+=1
    return numLen
def isArmstrong(num):
    revNum = 0
    numLen = calLen(num)

    temp = num
    while temp>0:
        n = (temp%10)**numLen
        revNum += n
        temp//=10
    if revNum == num:
        print(f"{num} is an armstrong number.")
    else: 
        print(f"{num} is not an armstrong number.")
isArmstrong(1634)