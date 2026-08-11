from src.contact import Contact


class ContactManager():
    def __init__(self) -> None:
        self.contacts = []

    def add_contact(self, contact_information):
        self.contacts.append(contact_information)

    def view_contact(self):
        return self.contacts

    def check_contact(self, contact_info):
        for index, contact in enumerate(self.contacts):
            for info in contact:
                if contact_info in info:
                    return index

        return None

    def search_contact(self, contact_info):
        contact_index = self.check_contact(contact_info=contact_info)

        if contact_index is None:
            return None
        
        return self.contacts[contact_index]
                    
    def update_contact(self, contact_info, contact_changes):
        contact_index = self.check_contact(contact_info=contact_info)

        if contact_index is None:
            return None
        
        self.contacts[contact_index] = contact_changes
        return True
    
    def delete_contact(self, contact_info):
        contact_index = self.check_contact(contact_info=contact_info)

        if contact_index is None:
            return None
        
        return self.contacts.pop(contact_index)
    