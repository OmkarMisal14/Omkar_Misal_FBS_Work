# 9. Write a program to check if entered number is a palindrome or not.
def isPalindrome(num):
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
    if revNum == num:
        print("The given number is palindrome")
    else:
        print("The given number is not a palindrome")
isPalindrome(12231)