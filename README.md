# 📖 Client Brief
A small business currently keeps customer phone numbers on paper.
They've asked you to build a simple console application to store and search contacts.
The data doesn't need a database yet.
Saving to a file is enough.

Need to create:
- menu (see below)
- features - remember doc strings
  - add contact
    - ask the user for:
      - name
      - phone
      - email
    - store the contact
  - view contacts
    - display every contact
  - search
    - search by name
  - delete
    - delete by name
  - save
    - save contacts to JSON
  - load
    - load contacts from JSON

- Stretch goals - to be added once everything is finished
  - edit contact
  - search by phone number
  - sort alphabetically
  - prevent duplicate name
  - count total contacts


## Menu
===== CONTACT BOOK =====

1. Add Contact

2. View Contacts

3. Search Contact

4. Delete Contact

5. Save Contacts

6. Load Contacts

7. Exit

1. Add Contact
Enter name:
Kalisha

Enter phone:
12345678

Enter email:
kalisha@email.com

contact = Contact(name, phone, email)

###
1. Display the menu
2. User chooses "Add Contact"
3. System asks user for name, phone and email
4. A Contact object is created and passed to ContactManager.
5. User is redirected to main menu
6. User chooses "View Contacts"
7. The menu displays all contacts currently stored by ContactManager.

# Delete Contact
# User enters name, contactmanager searches, If multiple are found main.py gives the user the results found and asks them which to delete.
# After the user has chosen, main.py calls the delete contact in manager
