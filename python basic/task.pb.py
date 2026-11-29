
students=[]

f=open("ak.txt","w")

def add_student():
    name=input("enter a name: ")
    tamil=int(input("Tamil : "))
    english=int(input("English : "))
    maths=int(input("Maths : "))
    science=int(input("science : "))
    social=int(input("Social : "))

    total=tamil+english+maths+science+social
    average=total/5

    if average>=90:
        grade="A"
    elif average>=75:
        grade="B"
    elif average>=50:
        grade="C"
    elif average>=35:
        grade="D"
    else:
        print("fail")

    student=[name,tamil,english,maths,science,social,total,average,grade]
    students.append(student)

    f = open("ak.txt", "a")

    f.write("-----------------------------\n")
    f.write("Name: " + name + "\n")
    f.write("Tamil: " + str(tamil) + "\n")
    f.write("English: " + str(english) + "\n")
    f.write("Maths: " + str(maths) + "\n")
    f.write("Science: " + str(science) + "\n")
    f.write("Social: " + str(social) + "\n")
    f.write("Total: " + str(total) + "\n")
    f.write("Average: " + str(average) + "\n")
    f.write("Grade: " + grade + "\n")
    f.write("-----------------------------\n")

    f.close()

    print("\nStudent added successfully")
    print("Name: ",name)
    print("Total: ",total)
    print("Average: ",average)
    print("Grade: ",grade)


def view_students():
    
    f=open("ak.txt", "r")
    data = f.read()
    f.close()
    if students == 0:
        print("\nNo students details availabe")
    else:
        print("\n--------student details-------")

        for student in students:
            print("--------------------")
            print("Name: ",student[0])
            print("Tamil: ",student[1])
            print("English: ",student[2])
            print("Maths: ",student[3])
            print("Science: ",student[4])
            print("S.science: ",student[5])
            print("Total: ",student[6])
            print("Average: ",student[7])
            print("Grade: ",student[8])

while True:
    print("\n=========Student Details========")
    print("1.Add students")
    print("2.View students")
    print("3.Exit")

    a=input("enter your choice: ")

    if a =="1":

     add_student()

    elif a =="2":

      view_students()

    elif a =="3":

        exit()
        print("Thank you")
        break
    else:
        print("\nInvalid choice")
        

    
    
    
