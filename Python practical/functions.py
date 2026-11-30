def student(name, roll_no, *args, **kwargs):
    print("Name: ",name)
    print("Roll no: ",roll_no)
    total= sum (args)
    cnt= len(args)
    avg=total/cnt
    print("Total marks: ",total)
    print("Average marks: ",avg)
    for key, value in kwargs.items():
        print(key, ":", value)

name = input("Enter name: ")
roll_no = int(input("Enter roll number: "))

n = int(input("Enter number of subjects: "))

marks = []

for i in range(n):
    mark = int(input("Enter marks: "))
    marks.append(mark)

course = input("Enter course: ")
college = input("Enter college: ")

student(name, roll_no, *marks, course=course, college=college)
