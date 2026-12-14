# Topic 4 - Exercise: contact book
# contacts are stored in a dict -> name: {"phone": ..., "email": ...}

contacts = {
    "Amit": {"phone": "9876543210", "email": "amit@example.com"},
    "Riya": {"phone": "9123456780", "email": "riya@example.com"},
    "Karan": {"phone": "9876543210", "email": "karan@example.com"},  # same phone as Amit
}


def show_menu():
    print()
    print("---- Contact Book ----")
    print("1. Add contact")
    print("2. Search contact")
    print("3. Delete contact")
    print("4. Show all contacts")
    print("5. Find duplicate phone numbers")
    print("6. Exit")


def add_contact():
    name = input("Name: ").strip().title()
    if name == "":
        print("Name can't be empty")
        return
    if name in contacts:
        print(name, "is already in the contact book")
        return
    phone = input("Phone: ").strip()
    email = input("Email: ").strip()
    contacts[name] = {"phone": phone, "email": email}
    print("Contact added")


def search_contact():
    text = input("Search name: ").strip().lower()
    found = False
    for name, info in contacts.items():
        if text in name.lower():
            print(f"{name} - {info['phone']} - {info['email']}")
            found = True
    if not found:
        print("No contact found")


def delete_contact():
    name = input("Name to delete: ").strip().title()
    if name in contacts:
        del contacts[name]
        print(name, "deleted")
    else:
        print("No contact with that name")


def show_all():
    if not contacts:
        print("Contact book is empty")
        return
    print(f"{'Name':<10} {'Phone':<12} Email")
    for name in sorted(contacts):
        info = contacts[name]
        print(f"{name:<10} {info['phone']:<12} {info['email']}")


def find_duplicate_phones():
    seen = set()
    duplicates = set()

    for info in contacts.values():
        phone = info["phone"]
        if phone in seen:
            duplicates.add(phone)
        else:
            seen.add(phone)

    if not duplicates:
        print("No duplicate phone numbers")
        return

    for phone in duplicates:
        names = []
        for name, info in contacts.items():
            if info["phone"] == phone:
                names.append(name)
        print(phone, "is saved for:", ", ".join(names))


while True:
    show_menu()
    choice = input("Choose 1-6: ").strip()

    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        show_all()
    elif choice == "5":
        find_duplicate_phones()
    elif choice == "6":
        print("Bye!")
        break
    else:
        print("Please choose a number from 1 to 6")
