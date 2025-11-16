# Contact Management System
# Created using simple Python code (run in IDLE)

contacts = {}  # Dictionary to store contact details

def add_contact():
    name = input("Enter name: ").title()
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")
    contacts[name] = {"Phone": phone, "Email": email, "Address": address}
    print(f"\n{name} added successfully!\n")

def view_contacts():
    if not contacts:
        print("\nNo contacts found.\n")
    else:
        print("\n---- Contact List ----")
        for name, info in contacts.items():
            print(f"Name: {name}")
            print(f"Phone: {info['Phone']}")
            print(f"Email: {info['Email']}")
            print(f"Address: {info['Address']}")
            print("-" * 25)
        print()

def search_contact():
    search = input("Enter name or phone to search: ").title()
    found = False
    for name, info in contacts.items():
        if search == name or search == info["Phone"]:
            print("\nContact found:")
            print(f"Name: {name}")
            print(f"Phone: {info['Phone']}")
            print(f"Email: {info['Email']}")
            print(f"Address: {info['Address']}\n")
            found = True
            break
    if not found:
        print("\nNo contact found.\n")

def update_contact():
    name = input("Enter the name of contact to update: ").title()
    if name in contacts:
        print("\nLeave blank if you don't want to change the field.")
        phone = input("New phone number: ")
        email = input("New email: ")
        address = input("New address: ")

        if phone:
            contacts[name]["Phone"] = phone
        if email:
            contacts[name]["Email"] = email
        if address:
            contacts[name]["Address"] = address

        print(f"\n{name}'s contact updated successfully!\n")
    else:
        print("\nContact not found.\n")

def delete_contact():
    name = input("Enter name of contact to delete: ").title()
    if name in contacts:
        del contacts[name]
        print(f"\n{name} deleted successfully!\n")
    else:
        print("\nContact not found.\n")

def main():
    while True:
        print("==== Contact Management System ====")
        print("1. Add Contact")
        print("2. View Contact List")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contacts()
        elif choice == "3":
            search_contact()
        elif choice == "4":
            update_contact()
        elif choice == "5":
            delete_contact()
        elif choice == "6":
            print("\nThank you for using Contact Management System!")
            break
        else:
            print("\nInvalid choice! Please try again.\n")

# Run the program
main()
