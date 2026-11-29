students = []

print("--- enter a students marks ---")


for i in range(1, 6):
    print(f"\n {i} student details:")
    name=input("Student Name: ")
    student_id= input("Student ID: ")
    
    python=int(input("Mark for Python: "))
    db=int(input("Mark for Database: "))
    cn=int(input("Mark for Computer Networks: "))
    web=int(input("Mark for Web Development: "))

    total=python+db+cn+web
     
    average=total/4
    
    if 90<=average<=100:
        grade="Grade A+"
    elif 80<=average<90:
        grade="Grade A"
    elif 70<=average<80:
        grade="Grade B"
    elif 60<=average<70:
        grade="Grade C"
    elif 50<=average<59:
        grade="Grade D"
    else:
        grade="Fail"

    if python < 40 or db < 40 or cn < 40 or web < 40:
        result = "Fail"
    else:
        result = "Pass"
        
    student_data= {"name":name,"id":student_id,"python":python,"db":db,"cn":cn,"web":web,"total":total,"avg":average,"grade":grade,"result":result}
    students.append(student_data)
    
    print("\n  STUDENTS RESULTS ")

    print("name:", name)
    print("id:",student_id)
    print("total:", total)
    print("avg:", average)
    print("grade:",grade)
    print("result:", result)
    print("--------------------")
        
