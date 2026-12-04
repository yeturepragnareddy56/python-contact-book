
import json
import os

FILE_NAME = "contacts.json"


# Load contacts from JSON file
def load_contacts():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            contacts = json.load(file)

        if isinstance(contacts, list):
            return contacts
        return []

    except (json.JSONDecodeError, OSError):
        return []


# Save contacts to JSON file
def save_contacts(contacts):
    with open(FILE_NAME, "w") as file:
        json.dump(contacts, file, indent=4)


# Add contact
def add_contact(contacts):
    name = input("Enter name: ")
    phone = input("Enter phone number: ")
    email = input("Enter email: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }

    contacts.append(contact)
    save_contacts(contacts)

    print("Contact added successfully!")


# List contacts
def list_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts found.")
    else:
        for contact in contacts:
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])


# Search contact
def search_contact(contacts):
    name = input("Enter name to search: ").lower()

    found = False

    for contact in contacts:
        if name in contact["name"].lower():
            print("\nName:", contact["name"])
            print("Phone:", contact["phone"])
            print("Email:", contact["email"])
            found = True

    if not found:
        print("Contact not found.")


# Edit contact
def edit_contact(contacts):
    name = input("Enter name to edit: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            print("Contact found!")

            contact["name"] = input("Enter new name: ")
            contact["phone"] = input("Enter new phone: ")
            contact["email"] = input("Enter new email: ")

            save_contacts(contacts)
            print("Contact updated successfully!")
            return

    print("Contact not found.")


# Delete contact
def delete_contact(contacts):
    name = input("Enter name to delete: ").lower()

    for contact in contacts:
        if name in contact["name"].lower():
            contacts.remove(contact)
            save_contacts(contacts)
            print("Contact deleted successfully!")
            return

    print("Contact not found.")


# Main menu
contacts = load_contacts()

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. List Contacts")
    print("3. Search Contact")
    print("4. Edit Contact")
    print("5. Delete Contact")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_contact(contacts)

    elif choice == "2":
        list_contacts(contacts)

    elif choice == "3":
        search_contact(contacts)

    elif choice == "4":
        edit_contact(contacts)

    elif choice == "5":
        delete_contact(contacts)

    elif choice == "6":
        print("Thank you for using Contact Book!")
        break

    else:
        print("Invalid choice. Try again.")
