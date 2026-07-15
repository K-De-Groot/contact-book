# Responsible for: storing, adding, removing, searching, viewing, saving and loading contacts.
# Business logic
from contact import Contact


class ContactManager:
    """Manages a collection of Contact objects"""

    def __init__(self):
        """Initialises an empty list of contacts"""
        self.contacts = []

    def add_contact(self, contact):
        """Adds a new contact to the list"""
        self.contacts.append(contact)

    def get_contacts(self):
        """View all contacts in the list"""
        # Returns the contacts, menu prints them
        return self.contacts

    def search_contacts(self, search_term):
        """Return contacts whose names contain the search term."""
        results = []

        for contact in self.contacts:
            if search_term.lower() in contact.name.lower():
                results.append(contact)

        return results

    def delete_contact(self, contact):
        """Delete contact in the list"""
        # Returns the matching contacts and lets main.py ask the user which one to delete

    def save_contacts(self):
        """Save contact in the list"""

    def load_contacts(self):
        """Load contact in the list"""
        # After loading, returned as a dictionary, ContactManger should turn this back into a contact object
        # 1. Read JSON, 2. Loop through each dictionary, 3. Create a contact, 4. Add it to self.contacts
        # JSON file = storage