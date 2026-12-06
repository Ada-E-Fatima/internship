# ---------------- Console Contact Book ----------------
# Contacts are stored in memory as a list of dictionaries.

contacts = []


def add_contact():
    """Ask for details and add a new contact."""
    name = input("Name: ").strip()
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    if name == "":
        print("Name cannot be empty.")
        return

    contact = {"name": name, "phone": phone, "email": email}
    contacts.append(contact)
    print(f"{name} added.")


def list_contacts():
    """Show all contacts with numbers."""
    if len(contacts) == 0:
        print("No contacts yet.")
        return

    for number, contact in enumerate(contacts, start=1):
        print(f"{number}. {contact['name']} | {contact['phone']} | {contact['email']}")


def search_contacts():
    """Find contacts whose name contains the search text."""
    text = input("Search name: ").strip().lower()
    found = False

    for contact in contacts:
        if text in contact["name"].lower():
            print(f"{contact['name']} | {contact['phone']} | {contact['email']}")
            found = True

    if not found:
        print("No contact found.")


def delete_contact():
    """Delete a contact by its name."""
    name = input("Name to delete: ").strip().lower()

    for contact in contacts:
        if contact["name"].lower() == name:
            contacts.remove(contact)
            print(f"{contact['name']} deleted.")
            return

    print("No contact with that name.")


def show_menu():
    print("\n===== Contact Book =====")
    print("1. Add contact")
    print("2. List contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")


while True:
    show_menu()
    choice = input("Choose (1-5): ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        list_contacts()
    elif choice == "3":
        search_contacts()
    elif choice == "4":
        delete_contact()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Please choose a number from 1 to 5.")