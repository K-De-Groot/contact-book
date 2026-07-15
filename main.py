# Responsible for: displaying the menu, reading user input, calling methods on ContactManager
# Responsible for talking to the user
# User interface

from contact import Contact
from contact_manager import ContactManager

manager = ContactManager()

while True:
    print("\n===== CONTACT BOOK =====")
    print("1. Add Contact")
    print("2. View Contacts")
    print("3. Search Contact")
    print("4. Delete Contact")
    print("5. Save Contacts")
    print("6. Load Contacts")
    print("7. Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        name = input("\nEnter your name: ")
        phone = input("Enter your phone number: ")
        email = input("Enter your email: ")

        contact = Contact(name, phone, email)
        manager.add_contact(contact)

        print("\nContact added successfully")

    elif choice == "2":
        contacts = manager.get_contacts()

        if not contacts:
            print("No contacts found")
        else:
            for saved_contact in contacts:
                print("\n")
                print(saved_contact.name)
                print(saved_contact.phone)
                print(saved_contact.email)

    elif choice == "3":
        search_term = input("\nEnter a name to search for: ")
        matches = manager.search_contacts(search_term)

        if not matches:
            print("\nNo matching contacts found.")
        else:
            for contact in matches:
                print(f"\nName: {contact.name}")
                print(f"Phone: {contact.phone}")
                print(f"Email: {contact.email}")

    elif choice == "4":

    elif choice == "5":

    elif choice == "6":

    elif choice == "7":
        print("\nGoodbye!")
        break

    else:
        print("Invalid option. Please choose between 1 and 7.")