# empty dictionary 
contact = {}

while True:
    print("\nContact Book App")
    print("1, Create contact")
    print("2, View contact")
    print("3, Update contact")
    print("4, Delete contact")
    print("5, Search contact")
    print("6, Count contact")
    print("7, Exit ")

    choice = input("Enter your choice:")
    
    if choice == "1":
        name = input('Enter your name:')
        if name in contact:
            print(f'Contact name {name} already exists!')
        else:
            age = input('Enter Age:')
            email = input("Enter your E-Mail:" )
            mobile = input("Enter mobile number:")
            contact[name] = {"age": int(age), "email": email, "mobile": mobile}
            print(f'Contact name {name} has been created successfully!')

    elif choice == "2":
        name = input("Enter contact name to view:")
        if name in contact:
            data = contact[name]
            print(f"Name: {name}, Age:{data['age']}, Mobile: {data['mobile']}, Email:{data['email']}")
        else:
            print("Contact not found")

    elif choice == "3":
        name = input("Enter name to update contact:")
        if name in contact:
            age = input("Enter your updated age:")
            email = input("Enter your updated email:")
            mobile = input("Enter your updated mobile number:")
            contact[name] = {"age": int(age), "email": email , "mobile": mobile}
        else:
            print("Contact not found!")

    elif choice == "4":
        name = input("Enter contact name to delete:")
        if name in contact:
            del contact[name]
            print(f"Contact name {name} has been deleted successfully!")
        else:
            print("Contact not found")

    elif choice == "5":
        search_name = input("Enter contact name to search:")    
        found = False
        for name, data in contact.items():
            if search_name.lower() in name.lower():
                print(f"Found Name {name}, Age:{data['age']}, Mobile:{data['mobile']}, Email:{data['email']}")
                found = True
        if not found:
            print("No contact found with the name")

    elif choice == "6":
        print(f"Total contact in your book :{len(contact)}")

    elif choice == "7":
        print("Good bye... Closing the program")
        break

    else:
        print("Invalid input")