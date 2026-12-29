
contacts = {}

def add_contact():
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    address = input("Enter address: ")

    contacts[name] = {
        "phone": phone,
        "email": email,
        "address": address
    }

    print("Contact Added Successfully!")


def view_contacts():
    if not contacts:
        print("No Contacts Found!")
    else:
        for name, details in contacts.items():
            print("\nName:", name)
            print("Phone:", details["phone"])
            print("Email:", details["email"])
            print("Address:", details["address"])


def search_contact():
    name = input("Enter name to search: ")

    if name in contacts:
        print("\nName:", name)
        print("Phone:", contacts[name]["phone"])
        print("Email:", contacts[name]["email"])
        print("Address:", contacts[name]["address"])
    else:
        print("Contact Not Found!")


def update_contact():
    name = input("Enter name to update: ")

    if name in contacts:
        phone = input("Enter new phone number: ")
        contacts[name]["phone"] = phone
        print("Contact Updated Successfully!")
    else:
        print("Contact Not Found!")


def delete_contact():
    name = input("Enter name to delete: ")

    if name in contacts:
        del contacts[name]
        print("Contact Deleted Successfully!")
    else:
        print("Contact Not Found!")


while True:
    print("\nCONTACT BOOK MANAGEMENT SYSTEM")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Update Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Exiting Contact Book. Goodbye!")
        break

    else:
        print("Invalid Choice! Please try again.")
