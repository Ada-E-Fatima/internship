# ---------------- Console Contact Book (functions + asserts) ----------------
# Contacts are stored in memory as a list of dictionaries.

contacts = []


def add_contact(contact_list, name, phone, email):
    """Add a contact to contact_list and return True.
    Return False if the name is empty."""
    if name.strip() == "":
        return False
    contact_list.append({"name": name.strip(), "phone": phone.strip(), "email": email.strip()})
    return True


def list_contacts(contact_list):
    """Return a list of text lines, one per contact, numbered from 1."""
    lines = []
    for number, contact in enumerate(contact_list, start=1):
        lines.append(f"{number}. {contact['name']} | {contact['phone']} | {contact['email']}")
    return lines


def find_contact(contact_list, text):
    """Return all contacts whose name contains text (not case-sensitive)."""
    text = text.strip().lower()
    return [c for c in contact_list if text in c["name"].lower()]


def delete_contact(contact_list, name):
    """Delete the contact with this exact name (not case-sensitive).
    Return True if deleted, False if not found."""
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
    while True:
        show_menu()
        choice = input("Choose (1-5): ").strip()

        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            if add_contact(contacts, name, phone, email):
                print(f"{name.strip()} added.")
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
            found = find_contact(contacts, input("Search name: "))
            if found:
                for c in found:
                    print(f"{c['name']} | {c['phone']} | {c['email']}")
            else:
                print("No contact found.")
        elif choice == "4":
            if delete_contact(contacts, input("Name to delete: ")):
                print("Contact deleted.")
            else:
                print("No contact with that name.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 5.")


# ---------------- Tests with assert ----------------
test_list = []

assert add_contact(test_list, "Ali", "0300", "ali@gmail.com") == True     # normal add
assert add_contact(test_list, "   ", "0311", "x@gmail.com") == False      # unusual: empty name
assert len(test_list) == 1                                                  # empty name was not added
assert list_contacts(test_list) == ["1. Ali | 0300 | ali@gmail.com"]      # list format
assert list_contacts([]) == []                                              # unusual: empty list
assert len(find_contact(test_list, "AL")) == 1                              # search ignores case
assert find_contact(test_list, "zzz") == []                                 # not found
assert delete_contact(test_list, "ALI") == True                             # delete ignores case
assert delete_contact(test_list, "Ali") == False                            # unusual: already deleted
assert test_list == []                                                      # list is empty again
print("All asserts passed.")


if __name__ == "__main__":
    main()