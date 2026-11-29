li = [1,2,3,4,5,6]
start = 0
end = len(li)-1
mid = (start+end)-1
while start<=d:
    li[start], li[end] = li[end], li[start]
    start+=1
    end-=1
print(li)