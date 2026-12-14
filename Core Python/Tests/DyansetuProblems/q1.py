# Create a list of student objects and arrange them according to marks without using sort (). AND STORED THIS IN THE FILE AND HANDLE THE EXCEPTION PROPERLY

class Student:
    def __init__(self, id,name, marks):
        self.id = id
        self.name = name
        self.marks = marks
    def getId(self):
        return self.id
    def setId(self, Id):
        self.id = Id
    def getName(self):
        return self.name
    def setName(self,name):
        self.name = name
    def getMarks(self):
        return self.marks
    def setMarks(self, marks):
        self.marks = marks
    def display(self):
        print(f"ID: {self.id}\t Name: {self.name}\t Marks: {self.marks}")
    def display_in_file(self):
        return f"ID: {self.id}\t Name: {self.name}\t Marks: {self.marks}"

s1 = Student(1, "Viraj", 83)
s2 = Student(2, "raj", 58)
s3 = Student(3, "Suraj", 50)
s4 = Student(4, "Gita", 96)
s5 = Student(5, "Sujata", 41)
li = [s1, s2, s3,s4, s5]

for i in range(len(li)):
    seen = i
    for j in range(i+1, len(li)):
        if li[seen].getMarks() > li[j].getMarks():
            seen = j
    li[i], li[seen]= li[seen] , li[i]

class Student:
    def __init__(self, id,name, marks):
        self.id = id
        self.name = name
        self.marks = marks
    def getId(self):
        return self.id
    def setId(self, Id):
        self.id = Id
    def getName(self):
        return self.name
    def setName(self,name):
        self.name = name
    def getMarks(self):
        return self.marks
    def setMarks(self, marks):
        self.marks = marks
    def display(self):
        print(f"ID: {self.id}\t Name: {self.name}\t Marks: {self.marks}")
    def display_in_file(self):
        return f"ID: {self.id}\t Name: {self.name}\t Marks: {self.marks}"

s1 = Student(1, "Viraj", 83)
s2 = Student(2, "raj", 58)
s3 = Student(3, "Suraj", 50)
s4 = Student(4, "Gita", 96)
s5 = Student(5, "Sujata", 41)
li = [s1, s2, s3,s4, s5]

for i in range(len(li)):
    seen = i
    for j in range(i+1, len(li)):
        if li[seen].getMarks() > li[j].getMarks():
            seen = j
    li[i], li[seen]= li[seen] , li[i]

try:
    with open("StudentRecord.txt", 'w') as f:
        for i in li:
            f.write(i.display_in_file() + "\n")

    print("Student records stored successfully!")

except FileNotFoundError:
    print("Error: File not found!")

except PermissionError:
    print("Error: Permission denied!")

except OSError as e:
    print("File handling error:", e)

except Exception as e:
    print("Unexpected error:", e)

