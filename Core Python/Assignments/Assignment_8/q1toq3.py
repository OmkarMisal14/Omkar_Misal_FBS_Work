# 1. Write a program to calculate area of rectangle
# 2. Area of cirle.
# 3. Write a program to find sum of following series using functions: 
def calRectangleArea(len, width):
    print("Area of Rectangle is:", len*width)
    CalCircleAre(5)

def CalCircleAre(rad):
    print("Area of Circle is:", (3.14*rad**2))


class SumOfSeries:
    def __init__(self, num):
        self.num = num
    def calSumOfSeries(self):
        sum = 0
        for i in range(1, self.num+1):
            sum+=i
        print("Sum of series (Regular Numbers)=", sum)
        sum = 1
        for i in range(1, self.num+1):
            temp = 0
            for j in range(i,0,-1):
                temp+=j
            sum+=temp
        print("Sum of series (Factorial Numbers)=", sum)
        sum = 0
        for i in range(1, self.num+1):
            sum+=(i**i)
        print("Sum of series (Res Numbers(ex. 1^1+2^2+...))=", sum)

s = SumOfSeries(100)
s.calSumOfSeries()

# if __name__ == "__main__":
#     calRectangleArea(2,3)
