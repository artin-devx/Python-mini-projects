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
                    return True
        return False
                    
    def update_contact(self, contact_info, contact_changes):
        for contact in self.contacts:
            if contact_info in contact:
                self.contacts[
                    self.contacts.index(contact)
                ] = contact_changes

    def delete_contact(self, contact_info):
        for contact in self.contacts:
            if contact_info in contact:
                self.contacts.remove(contact)