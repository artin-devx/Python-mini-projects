from src.contact import Contact


class ContactManager():
    def __init__(self) -> None:
        self.contacts = []

    def add_contact(self, contact_information):
        self.contacts.append(contact_information)

    def view_contact(self):
        print(self.contacts)

    def search_contact(self, contact_info):
        for contact in self.contacts:
            for info in contact:
                if contact_info in info:
                    print(contact)

    def update_contact(self):
        pass

    def delete_contact(self):
        ...
