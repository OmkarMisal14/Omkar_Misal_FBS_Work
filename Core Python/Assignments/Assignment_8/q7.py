# 7. Write a program to find sum of digits of a number.

def sumOfDigits(num):
    sum = 0
    temp = num
    while temp>0:
        n = temp%10
        sum+=n
        temp = temp//10
    print("Sum of digits are", sum)


sumOfDigits(1234)