# Responsible for: storing, adding, removing, searching, viewing, saving and loading contacts.
# Business logic
from contact import Contact
import json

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
        self.contacts.remove(contact)

    def save_contacts(self):
        """Save all contacts to a JSON file"""
        contact_list = []

        for contact in self.contacts:
            contact_list.append({
                "name": contact.name,
                "phone": contact.phone,
                "email": contact.email
            })

        with open("contacts.json", "w", encoding="utf-8") as file:
            json.dump(contact_list, file, indent=4, ensure_ascii=False)

    def load_contacts(self):
        """Load contacts from a JSON file"""

        try:
            with open("contacts.json", "r", encoding="utf-8") as file:
                contact_data = json.load(file)

        except FileNotFoundError:
            return False

        self.contacts = []

        for contact_dict in contact_data:
            contact = Contact(
                contact_dict["name"],
                contact_dict["phone"],
                contact_dict["email"]
            )
            self.contacts.append(contact)

        return True