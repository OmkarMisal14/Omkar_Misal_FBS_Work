# Implemented merge sort

li = [13, 3, 8, 9, 5 ,1 ,33]
print("Before swapping: ", li)
def conqure(li, start, mid, end):
    left = start
    right = mid+1
    tem = []
    while left<=mid and right<=end:
        if li[left] <li[right]:
            tem.append(li[left])
            left+=1
        else:
            tem.append(li[right])
            right+=1
    while left<=mid:
        tem.append(li[left])
        left+=1
    while right<=end:
        tem.append(li[right])
        right+=1
    for i in range(len(tem)):
        li[start+i] = tem[i]
def divide(li, start, end):
    if start<end: 
        mid= (start+end)//2
        divide(li, start, mid)#left side
        divide(li, mid+1, end)#Right side
        conqure(li, start, mid, end)

divide(li, 0, len(li)-1)
print("After sorting: ", li)
