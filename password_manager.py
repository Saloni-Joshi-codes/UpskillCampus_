import os

FILE_NAME = "passwords.txt"

# Create file if it doesn't exist
if not os.path.exists(FILE_NAME):
    open(FILE_NAME, "w").close()


def add_password():
    website = input("Enter Website: ")
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    with open(FILE_NAME, "a") as file:
        file.write(f"{website},{username},{password}\n")

    print("\nPassword Added Successfully!\n")


def view_passwords():
    print("\n===== Saved Passwords =====")

    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    if not data:
        print("No passwords found.\n")
        return

    for i, line in enumerate(data, start=1):
        website, username, password = line.strip().split(",")
        print(f"{i}. Website : {website}")
        print(f"   Username: {username}")
        print(f"   Password: {password}")
        print("-" * 35)

    print()


def search_password():
    website = input("Enter Website to Search: ")

    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    found = False

    for line in data:
        w, u, p = line.strip().split(",")
        if w.lower() == website.lower():
            print("\nPassword Found")
            print("Website :", w)
            print("Username:", u)
            print("Password:", p)
            found = True

    if not found:
        print("No record found.")


def update_password():
    website = input("Enter Website to Update: ")

    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    updated = False

    with open(FILE_NAME, "w") as file:
        for line in data:
            w, u, p = line.strip().split(",")

            if w.lower() == website.lower():
                print("Record Found")
                u = input("Enter New Username: ")
                p = input("Enter New Password: ")
                updated = True

            file.write(f"{w},{u},{p}\n")

    if updated:
        print("Updated Successfully.")
    else:
        print("Website not found.")


def delete_password():
    website = input("Enter Website to Delete: ")

    with open(FILE_NAME, "r") as file:
        data = file.readlines()

    deleted = False

    with open(FILE_NAME, "w") as file:
        for line in data:
            w, u, p = line.strip().split(",")

            if w.lower() != website.lower():
                file.write(line)
            else:
                deleted = True

    if deleted:
        print("Deleted Successfully.")
    else:
        print("Website not found.")


while True:

    print("\n========== PASSWORD MANAGER ==========")
    print("1. Add Password")
    print("2. View Passwords")
    print("3. Search Password")
    print("4. Update Password")
    print("5. Delete Password")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_password()

    elif choice == "2":
        view_passwords()

    elif choice == "3":
        search_password()

    elif choice == "4":
        update_password()

    elif choice == "5":
        delete_password()

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")