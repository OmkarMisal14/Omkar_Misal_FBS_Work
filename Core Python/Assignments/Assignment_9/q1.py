# 1. Write a program to find sum of following series using recursive functions:
# i. 1! + 2! + 3! + 4! +..... + n!
# Note : For fact and sum two recursive functions

def recursion(num):
    if num<=1:
        return num

    temp = num*recursion(num-1)
    return temp
def sumOfNum(start, end, total):
    if start > end:
        return total
    total += recursion(start)  
    return sumOfNum(start+1, end, total)

num = int(input("Enter a num value: "))

n = sumOfNum(1, num,0)
print(n)
