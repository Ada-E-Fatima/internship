
import json

# ---------------- Console Contact Book ----------------

# Contacts are stored in a list of dictionaries.
contacts = []


# Load contacts from JSON file
def load_contacts():
    try:
        with open("contacts.json", "r", encoding="utf-8") as f:
            data = json.load(f)

        # Check if loaded data is a list
        if not isinstance(data, list):
            raise ValueError("Contact data must be a list.")

        # Validate each contact
        for contact in data:
            if not isinstance(contact, dict):
                raise ValueError("Invalid contact record.")

            if not all(
                isinstance(contact.get(key), str)
                for key in ("name", "phone", "email")
            ):
                raise ValueError("Invalid contact information.")

            if not contact["name"].strip():
                raise ValueError("Contact name cannot be empty.")

        print("Contacts loaded successfully!")
        return data

    except FileNotFoundError:
        print("No contact file found. Starting with an empty list.")
        return []

    except (json.JSONDecodeError, ValueError):
        print("Contact file is empty or damaged. Starting with an empty list.")
        return []

    except OSError:
        print("Unable to read contact file. Starting with an empty list.")
        return []


# Save contacts into JSON file
def save_contacts(contact_list):
    try:
        with open("contacts.json", "w", encoding="utf-8") as f:
            json.dump(contact_list, f, indent=2)

        print("Contacts saved successfully!")
        return True

    except OSError:
        print("Error: Unable to save contacts.")
        return False


def add_contact(contact_list, name, phone, email):
    """Add a contact and return True.
    Return False if the name is empty."""

    if name.strip() == "":
        return False

    contact_list.append({
        "name": name.strip(),
        "phone": phone.strip(),
        "email": email.strip()
    })

    return True


def list_contacts(contact_list):
    """Return numbered contact lines."""

    lines = []

    for number, contact in enumerate(contact_list, start=1):
        lines.append(
            f"{number}. {contact['name']} | "
            f"{contact['phone']} | {contact['email']}"
        )

    return lines


def find_contact(contact_list, text):
    """Find contacts by name, ignoring case."""

    text = text.strip().lower()

    return [
        c for c in contact_list
        if text in c["name"].lower()
    ]


def delete_contact(contact_list, name):
    """Delete contact by exact name, ignoring case."""

    name = name.strip().lower()

    for contact in contact_list:
        if contact["name"].lower() == name:
            contact_list.remove(contact)
            return True

    return False


def show_menu():
    """Print the menu."""

    print("\n===== Contact Book =====")
    print("1. Add contact")
    print("2. List contacts")
    print("3. Search contact")
    print("4. Delete contact")
    print("5. Exit")


def main():
    """Main loop of the contact book application."""

    global contacts

    # Load saved contacts when program starts
    contacts = load_contacts()

    while True:
        show_menu()

        try:
            choice = input("Choose (1-5): ").strip()

        except (EOFError, KeyboardInterrupt):
            print("\nInput interrupted.")
            save_contacts(contacts)
            break

        if choice == "1":

            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")

            if add_contact(contacts, name, phone, email):
                print(f"{name.strip()} added.")
                save_contacts(contacts)
            else:
                print("Name cannot be empty.")

        elif choice == "2":

            lines = list_contacts(contacts)

            if lines:
                for line in lines:
                    print(line)
            else:
                print("No contacts yet.")

        elif choice == "3":

            found = find_contact(
                contacts,
                input("Search name: ")
            )

            if found:
                for c in found:
                    print(
                        f"{c['name']} | "
                        f"{c['phone']} | {c['email']}"
                    )
            else:
                print("No contact found.")

        elif choice == "4":

            if delete_contact(
                contacts,
                input("Name to delete: ")
            ):
                print("Contact deleted.")
                save_contacts(contacts)
            else:
                print("No contact with that name.")

        elif choice == "5":

            save_contacts(contacts)
            print("Goodbye!")
            break

        else:
            print("Please choose a number from 1 to 5.")


# ---------------- Tests with assert ----------------

test_list = []

assert add_contact(
    test_list, "Ali", "0300", "ali@gmail.com"
) == True

assert add_contact(
    test_list, "   ", "0311", "x@gmail.com"
) == False

assert len(test_list) == 1

assert list_contacts(test_list) == [
    "1. Ali | 0300 | ali@gmail.com"
]

assert list_contacts([]) == []

assert len(find_contact(test_list, "AL")) == 1

assert find_contact(test_list, "zzz") == []

assert delete_contact(test_list, "ALI") == True

assert delete_contact(test_list, "Ali") == False

assert test_list == []

print("All asserts passed!")


if __name__ == "__main__":
    main()
