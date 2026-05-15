# Help Desk Management Expert System

def help_desk():

    while True:

        print("\n===== HELP DESK MANAGEMENT SYSTEM =====")

        print("1. Password Reset")

        print("2. Internet Issue")

        print("3. Software Installation")

        print("4. Printer Problem")

        print("5. Exit")

        choice = input("Enter your choice: ")

        # Password Reset
        if choice == '1':

            print("\nExpert Advice:")

            print("1. Go to login page")

            print("2. Click on 'Forgot Password'")

            print("3. Enter registered email")

            print("4. Reset your password")

        # Internet Issue
        elif choice == '2':

            print("\nExpert Advice:")

            print("1. Check WiFi connection")

            print("2. Restart router")

            print("3. Check network cables")

            print("4. Contact ISP if issue continues")

        # Software Installation
        elif choice == '3':

            print("\nExpert Advice:")

            print("1. Download software from official website")

            print("2. Run setup file")

            print("3. Follow installation steps")

            print("4. Restart computer if required")

        # Printer Problem
        elif choice == '4':

            print("\nExpert Advice:")

            print("1. Check printer power")

            print("2. Check paper and ink")

            print("3. Reconnect printer cable")

            print("4. Restart printer")

        # Exit
        elif choice == '5':

            print("Exiting Help Desk System...")

            break

        else:

            print("Invalid Choice! Please try again.")


# Main Function
help_desk()