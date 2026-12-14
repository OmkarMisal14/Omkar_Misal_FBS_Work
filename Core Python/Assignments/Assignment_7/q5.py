for i in range(1, 6):
    for j in range(1, 6-i):
        print(" ", end=' ')
    for g in range(1, 6):
        if  g == 1 or g == i or i ==5:
            print(g, end=' ')
        else:
            print(" ", end=' ')
    print()