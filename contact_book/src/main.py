from src.contact import Contact
from src.contact_manager import ContactManager


def main():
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
            ...

        elif user_choice == 2:
            ...

        elif user_choice == 3:
            ...

        elif user_choice == 4:
            ...

        elif user_choice == 5:
            ...

if __name__ == "__main__":
    main()
