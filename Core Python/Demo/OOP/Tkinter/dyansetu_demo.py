import tkinter as t
root = t.Tk()
root.title("First GUI")
root.geometry("600x400")

# Checkbox and Radio button 
# var1 = t.IntVar()
# var2 = t.IntVar()
# v1 = t.BooleanVar()
# t.Checkbutton(root, text="Python", variable=v1).pack()
# t.Checkbutton(root, text="Java", variable=var2).pack()

# def show():
#     print("Python:", v1.get())
#     print("Java:", var2.get())

# t.Button(root, text = "Submit", command=show).pack()

gender = t.StringVar()
t.Radiobutton(root, text = "Male", value = "Male", variable=gender).pack()
t.Radiobutton(root, text = "Female", value = "Female", variable=gender).pack()
t.Radiobutton(root, text = "Other", value = "Other", variable=gender).pack()
def show():
    print(gender.get())
t.Button(root, text = "Show", command = show).pack()
root.mainloop()
