from src.contact import Contact
from src.contact_manager import ContactManager


def main():
    contact_manager = ContactManager()

    while True:
        try:
            user_choice = int(
                input(
                    (
                        "Enter a number between following options."
                        "\n1: add contact."
                        "\n2: view contact."
                        "\n3: search contact."
                        "\n4: update contact."
                        "\n5: delete contact."
                        "\n6: Exit"
                        "\n:"
                    )
                )
            )

        except ValueError:
            print("Invalid input. Pleas try again.")

        if user_choice == 6:
            break

        elif user_choice < 1 or user_choice > 6:
            print("Enter a number between 1 to 6.")

        elif user_choice == 1:
            name = input("Enter contact name:")
            while True:
                try:
                    phone_number = int(input("Enter contact phone number:"))
                    break
                except ValueError:
                    print("Invalid input. Pleas try again.")

            email_adress = input("Enter contact email adress(Enter to pass):")
            new_contact = Contact(
                name=name,
                phone_number=phone_number,
                email_adress=email_adress
            )
            contact_manager.add_contact(new_contact.generate_contact())

        elif user_choice == 2:
            for contact in contact_manager.view_contact():
                print(
                        (
                            f"name: {contact[0]}"
                            f"\nphone_number: {contact[1]}"
                            f"\nemail: {contact[2]}"
                            "\n------------------------------------------"
                        )
                )

        elif user_choice == 3:
            contact_info = input("Enter contact name or phone or email:")
            contact = contact_manager.search_contact(contact_info)

            if contact is None:
                print("Contact not found.")
                continue

            print(contact)

        elif user_choice == 4:
            contact_info = input("Enter contact name or phone or email:")
            name = input("Enter contact name:")
            phone_number = input("Enter contact phone number:")
            email_adress = input("Enter contact email adress(Enter to pass):")
            contact = contact_manager.update_contact(
                contact_info=contact_info, 
                contact_changes=[name, phone_number, email_adress]
            )

            if contact is None:
                print("Contact not found.")

            else:
                print("Contact updated.")

        elif user_choice == 5:
            contact_info = input("Enter contact name or phone or email:")
            contact = contact_manager.delete_contact(contact_info)
            
            if contact is None:
                print("Contact not found.")
                continue
            print(contact)

if __name__ == "__main__":
    main()
