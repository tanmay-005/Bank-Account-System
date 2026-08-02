# Contact Management System
class Contact:
    def __init__ (self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email

    def display(self):
        print(f"{self.name} | {self.phone} | {self.email}")

    def update_phone(self, new_phone):
        self.phone = new_phone


class ContactBook:
    def __init__(self):
        self.contacts = []

    def add_contacts(self, contact):
        self.contacts.append(contact)
        print(f"Added {contact.name} to contact book.")

    def view_all(self):
        if not self.contacts:
            print("No contacts saved yet.")
            return
        for i, c in enumerate(self.contacts, start=1):
            print(f"{i}.", end=" ")
            c.display()

    def search(self,name):
        results = [c for c in self.contacts if name.lower() in c.name.lower()]
        if not results:
            print("No matching contact found.")
        for c in results:
            c.display()

    def delete_contact(self,name):
        for c in self.contacts:
            if c.name.lower() == name.lower():
                self.contacts.remove(c)
                print(f"Deleted {name}.")
                return
        print("Contact not found.")

def main():
    book = ContactBook()
    menu = """
    1. Add Contact
    2. View All Contacts
    3. Search Contact
    4. Delete Contact
    5. Exit
    """

    while True:
        print(menu)
        choice = input("Choose an option: ")
        if choice == "1":
            name = input("Name: ")
            phone = input("Phone: ")
            email = input("Email: ")
            book.add_contacts(Contact(name, phone, email))
        elif choice == "2":
            book.view_all()
        elif choice == "3":
            name = input("Search name: ")
            book.search(name)
        elif choice == "4":
            name = input("Name to delete: ")
            book.delete_contact(name)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()