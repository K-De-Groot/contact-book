# Responsible for holding contact information and representing a single person.
# Model
class Contact:
    """Class for contacts"""
    def __init__(self, name: str, phone: str, email: str):
        self.name = name
        self.phone = phone
        self.email = email

    def __str__(self):          # Can use to print contact
        """Return string representation of contact"""
        return f"{self.name} - {self.phone} - {self.email}"