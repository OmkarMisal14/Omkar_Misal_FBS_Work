# 2. Write a program to check if given number is Armstrong or not using recursive function. 

def calLen(num):
    temp = num
    numLen = 0
    while temp>0:
        temp //=10
        numLen+=1
    return numLen

def isArmstrong(num , lenn, total):
    