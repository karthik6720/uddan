
clg = input("Enter your college name: ")
print(f"Welcome to {clg} college")

print("Select your department:")
print("1. CSE")
print("2. ECE")

dept = input("Enter your department (cse/ece): ").lower()

if dept == "cse":
    print("You have selected Computer Science Engineering department.")

    print("Select employee:")
    print("1. employee1")
    print("2. employee2")

    emp = input("Enter your employee: ").lower()

    if emp == "employee1":
        print("You have selected employee1.")
        print("Name: John Doe")
        print("Designation: Assistant Professor")
        print("Email: john@gmail.com")
        print("Phone: 1234567890")

    elif emp == "employee2":
        print("You have selected employee2.")
        print("Name: Jane Smith")
        print("Designation: Associate Professor")
        print("Email: jane@gmail.com")
        print("Phone: 0987654321")

    else:
        print("Invalid employee selection.")


elif dept == "ece":
    print("You have selected Electronics and Communication Engineering department.")

    print("Select employee:")
    print("1. employee1")
    print("2. employee2")

    emp = input("Enter your employee: ").lower()

    if emp == "employee1":
        print("You have selected employee1.")
        print("Name: Rahul Kumar")
        print("Designation: Assistant Professor")
        print("Email: rahul@gmail.com")
        print("Phone: 9876543210")

    elif emp == "employee2":
        print("You have selected employee2.")
        print("Name: Priya Sharma")
        print("Designation: Associate Professor")
        print("Email: priya@gmail.com")
        print("Phone: 9876501234")

    else:
        print("Invalid employee selection.")
