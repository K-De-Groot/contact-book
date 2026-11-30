# Contact Book
A menu-driven Python console application for managing 
contacts, with JSON-based data persistence.

**Project type:** Independent learning project  
**Completed:** July 2026

## Project Overview
This project was developed as part of my backend development
refresher before starting my second year of Backend Programming
at Goxstad Akademiet.

The project focuses on object-oriented programming, separation
of concerns, collection management and file-based data persistence.

## Features
- Add new contacts.
- View all saved contacts.
- Search contacts by name using case-insensitive searching.
- Delete contacts.
- Save contacts to a JSON file.
- Load contacts from a JSON file.
- Navigate through a menu-driven console interface.

## Technologies
| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| JSON | Data persistence |
| Git / GitHub | Version control |

## Technical Concepts
- Object-oriented programming (OOP).
- Classes, objects and constructors.
- Collection management and searching.
- JSON serialisation and deserialisation.
- File handling.
- Basic error handling.
- Separation of concerns.
- Modular application structure.

## Project Structure
```text
contact-book/
├── main.py              # Console user interface
├── contact.py           # Contact model
├── contact_manager.py   # Contact management logic
├── contacts.json        # Locally generated contact data
├── README.md
└── .gitignore
```

## Application Architecture
The application separates its responsibilities into three
main modules:

| Module | Responsibility |
|---|---|
| `main.py` | User interaction and menu navigation |
| `contact.py` | Represents individual contacts |
| `contact_manager.py` | Manages contacts, searching and data persistence |

This separation keeps user interaction independent from
contact management logic and makes the application easier
to maintain and extend.

## Example
```text
===== CONTACT BOOK =====

1. Add Contact
2. View Contacts
3. Search Contact
4. Delete Contact
5. Save Contacts
6. Load Contacts
7. Exit
```

## Installation and Setup
### Prerequisites
- Python 3.13
- Git

### Clone the Repository
```bash
git clone https://github.com/K-De-Groot/contact-book.git
cd contact-book
```

### Run the Application
```bash
python main.py
```

The application uses JSON for local data storage.

## Future Improvements
- Edit existing contacts.
- Search by phone number or email address.
- Improve input validation and error handling.
- Prevent duplicate contacts.
- Assign unique identifiers to contacts.
- Introduce automated testing.
- Replace JSON storage with a relational database.

## Author
**Kalisha De Groot**

Backend Programming Student at Goxstad Akademiet (2025–2027).

- [GitHub](https://github.com/K-De-Groot)
- [LinkedIn](https://www.linkedin.com/in/kalisha-de-groot-a450861a9/)
