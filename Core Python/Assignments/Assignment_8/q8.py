# 8.  Write a program find reverse of a number

def revNumber(num):
    revNum = 0
    numLen = 0
    temp = num
    while temp>0:
        temp //=10
        numLen+=1
    temp = num
    while temp>0:
        n = temp%10
        for i in range(1,numLen):
            n  = n*10
        revNum += n
        numLen-=1
        temp//=10
    print(f"The reverced number is {revNum}")
revNumber(1323)