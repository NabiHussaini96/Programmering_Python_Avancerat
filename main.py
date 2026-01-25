contacts=[
    {"name": "Anna", "phone": "0701234567"},
    {"name": "Erik", "phone": "0769498411"}
]
def show_menu():
    print("\n--- Contact Register---")
    print("1. Add contact")
    print("2. View contact")
    print("3. Exit")
def add_contact():
    while True:
        name = input("Enter name")
        if name == "":
            print("Error: Name cannot be empty.")
        elif not name.isalpha():
            print("Error: Name must contain only letters.")
        else:
            break
    while True:
        phone = input("Enter Phon number:")
        if not phone.isdigit():
            print("Error: Phone number must contain only digits.")
        elif len(phone) !=10:
            print("Error: Phone number must contain exactly 10 digits.")
        else:
            break
    contact={
        "name":name,
        "phone": phone
    }
    contacts.append(contact)
    print("Contact added succesfully!")
def show_contacts():
    if not contacts:
        print(" No contacts saved.")
    else:
        print("\nSaved contacts:")
        for i, contact in enumerate(contacts, start=1):
            print(f"{i}. Name: {contact['name']}, phone: {contact['phone']}")
def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-3:)")
        if choice == "1":
            add_contact()
        elif choice == "2":
            show_contacts()
        elif choice == "3":
            print("Program ended.")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__== "__main__":
    main()