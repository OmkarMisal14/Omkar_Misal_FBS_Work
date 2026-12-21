# 3. Write a Python program that reads a text file provided by the user and counts the total number of words in the file. Output the word count to the console.
try:
    f = open("E:/Programs/FBS/Core Python/Tests/Test8/que3/abc.txt", 'r')
    s = f.read()
    li = s.split()
    print(len(li))
except Exception as e:
    print(e)