from database import admin
from customer import login, sign_up
from admin import admin_panel


def main():
    while True:
        print("\n------ Main Menu ------")
        print("1- Log In")
        print("2- Sign Up")
        print("3- Exit")
        print("4- Admin Login")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            login()

        elif choice == "2":
            sign_up()

        elif choice == "3":
            print("Goodbye!")
            break

        elif choice == "4":

            username = input("Admin username: ")
            password = input("Admin password: ")
            
            if username == admin["username"] and password == admin["password"]:
                print("Admin login successful!")
                admin_panel()
            else:
                print("Invalid admin credentials!")
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
