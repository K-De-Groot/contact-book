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
        name = input("\nEnter the contact's name: ")
        phone = input("Enter the contact's phone number: ")
        email = input("Enter the contact's email: ")

        contact = Contact(name, phone, email)
        manager.add_contact(contact)

        print("\nContact added successfully")

    elif choice == "2":
        contacts = manager.get_contacts()

        if not contacts:
            print("No contacts found")
        else:
            for saved_contact in contacts:
                print(f"\nName: {saved_contact.name}")
                print(f"Phone: {saved_contact.phone}")
                print(f"Email: {saved_contact.email}")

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
        search_term = input("\nEnter the name of the contact you wish to delete: ")
        matches = manager.search_contacts(search_term)

        if not matches:
            print("\nNo matching contacts found.")

        elif len(matches) == 1:
            manager.delete_contact(matches[0])
            print("\nContact deleted successfully")

        else:
            print("\nMultiple contacts found:")

            for index, contact in enumerate(matches, start=1):
                print(f"{index}. {contact.name} - {contact.phone} - {contact.email}")

            try:
                choice_index = int(input("\nChoose which contact to delete: ")) - 1

                if 0 <= choice_index < len(matches):
                    manager.delete_contact(matches[choice_index])
                    print("\nContact deleted successfully")
                else:
                    print("\nInvalid selection.")

            except ValueError:
                print("\nPlease enter a number.")

    elif choice == "5":
        manager.save_contacts()
        print("\nContacts saved successfully")

    elif choice == "6":
        loaded = manager.load_contacts()

        if loaded:
            print("\nContacts loaded successfully.")
        else:
            print("\nNo saved contacts file was found.")

    elif choice == "7":
        print("\nGoodbye!")
        break

    else:
        print("Invalid option. Please choose between 1 and 7.")