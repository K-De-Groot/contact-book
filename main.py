# Responsible for: displaying the menu, reading user input, calling methods on ContactManager
# Responsible for talking to the user
# User interface
from idlelib.mainmenu import menudefs

from contact import Contact
from contact_manager import ContactManager

manager = ContactManager()

name = input("\nEnter your name: ")
phone = input("Enter your phone number: ")
email = input("Enter your email: ")

contact = Contact(
    name,
    phone,
    email
)

manager.add_contact(contact)

contacts = manager.get_contacts()

for saved_contact in contacts:
    print(saved_contact.name)
    print(saved_contact.phone)
    print(saved_contact.email)

