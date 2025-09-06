contacts = {}

def add_contact():
    name = input("Enter contact name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")
    contacts[name] = {"Phone": phone, "Email": email}
    print(f"Contact '{name}' added successfully!")

def view_contacts():
    if not contacts:
        print("No contacts found.")
    else:
        print("\n=== Contact List ===")
        for name, info in contacts.items():
            print(f"{name} | {info['Phone']} | {info['Email']}")

def search_contact():
    name = input("Enter name to search: ")
    if name in contacts:
        print(f"{name} |{contacts[name]['Phone']} | {contacts[name]['Email']}")
    else:
        print(" Contact not found.")

def update_contact():
    name = input("Enter name to update: ")
    if name in contacts:
        phone = input("Enter new phone number: ")
        email = input("Enter new email: ")
        contacts[name] = {"Phone": phone, "Email": email}
        print(f" Contact '{name}' updated successfully!")
    else:
        print(" Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ")
    if name in contacts:
        del contacts[name]
        print(f" Contact '{name}' deleted successfully!")
    else:
        print(" Contact not found.")

def contact_book():
    while True:
        print("\n===CONTACT BOOK ===")
        print("1. Add Contact")
        print("2. View Contacts")
        print("3. Search Contact")
        print("4. Update Contact")
        print("5. Delete Contact")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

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
            print("Invalid choice, please try again.")

contact_book()
