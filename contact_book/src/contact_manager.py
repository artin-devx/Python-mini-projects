from src.contact import Contact


class ContactManager():
    def __init__(self) -> None:
        self.contacts = []

    def add_contact(self, contact_information):
        self.contacts.append(contact_information)

    def view_contact(self):
        print(self.contacts)

    def delete_contact(self):
        ...

    def update_contact(self):
        pass

    def search_contact(self):
        pass
