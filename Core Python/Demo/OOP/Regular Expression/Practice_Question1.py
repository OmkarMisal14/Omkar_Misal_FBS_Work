# WAP A PROGRAM TO IMPLEMENT SELECTION SORT
li = [1,2,343,4,5,6,]
for i in range(len(li)):
    min = i
    for j in range(i+1, len(li)):
        if li[j]<li[min]:
            min = j
    li[i], li[min] = li[min] , li[i]

print(li)