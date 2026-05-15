# Information Management Expert System

database = {}


def add_record():

    roll_no = input("Enter Roll Number: ")

    name = input("Enter Name: ")

    marks = input("Enter Marks: ")

    database[roll_no] = {
        "Name": name,
        "Marks": marks
    }

    print("Record Added Successfully!")


def search_record():

    roll_no = input("Enter Roll Number to Search: ")

    if roll_no in database:

        print("\nStudent Record Found")

        print("Roll No:", roll_no)

        print("Name:", database[roll_no]["Name"])

        print("Marks:", database[roll_no]["Marks"])

    else:

        print("Record Not Found!")


def display_records():

    if len(database) == 0:

        print("No Records Available!")

    else:

        print("\nAll Student Records")

        for roll_no, details in database.items():

            print("-------------------")

            print("Roll No:", roll_no)

            print("Name:", details["Name"])

            print("Marks:", details["Marks"])


# Main Program
while True:

    print("\n===== Information Management Expert System =====")

    print("1. Add Record")

    print("2. Search Record")

    print("3. Display All Records")

    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':

        add_record()

    elif choice == '2':

        search_record()

    elif choice == '3':

        display_records()

    elif choice == '4':

        print("Exiting Program...")

        break

    else:

        print("Invalid Choice!")