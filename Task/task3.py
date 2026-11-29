 
while True:

    print("\n===== STUDENT RECORD =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    a= input("Enter your choice: ")
    

    if a == "1":
        id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        course = input("Enter Course: ")
        mark = input("Enter Mark: ")
      

        f = open("students.txt", "a")
        f.write("ID    Name    Course    Mark\n")
        f.write("----------------------------\n")
        f.write(id + " " + name + "    " + course + "       " + mark + "\n")
        f.close()

        print("Student added successfully")

    elif a == "2":
        f = open("students.txt", "r")
        data = f.read()
        f.close()

        if data == "":
            print("No student records found.")
        else:
            print(data)

    elif a == "3":
        print("Thank you")
        break

    else:
        print("\nInvalid choice")
        
