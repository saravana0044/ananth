contacts = []

while True:

    print("\n==============================")
    print("       CONTACT BOOK")
    print("==============================")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        cid = input("Enter Contact ID: ")
        name = input("Enter Name: ")
        phone = input("Enter Phone Number: ")
        email = input("Enter Email: ")
        city = input("Enter City: ")

        file = open("contacts.txt", "a")
        file.write("ID    Name    phone    email   city\n")
        file.write("---------------------------------------\n")
        file.write(cid + " " + name + "  " + phone + "   " + email + "   "+city+"\n")

        with open("contacts.txt", "a") as file:
            
         contact = [cid, name, phone, email, city]

         contacts.append(contact)
            

        print("Contact added successfully.")

    elif choice == "2":

        try:
            file = open("contacts.txt", "r")
            
            print("\nID     Name       Phone          Email              City")
            print("------------------------------------------------------------")

            print(file.read())

            file.close()

        except:
            print("No contacts found.")

    elif choice == "3":

        cid = input("Enter Contact ID: ")

        for contact in contacts:

            if contact[0] == cid:
                print("\nContact Found")
                print("--------------------------")
                print("ID    :", contact[0])
                print("Name  :", contact[1])
                print("Phone :", contact[2])
                print("Email :", contact[3])
                print("City  :", contact[4])

    elif choice == "4":

        cid = input("Enter Contact ID: ")

        for contact in contacts:

            if contact[0] == cid:
                contacts.remove(contact)
                print("Contact deleted successfully.")
                break

    elif choice == "5":

        print("Thank you!")
        break

    else:
        print("Invalid choice")
