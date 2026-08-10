class Contact():
    def __init__(
            self,
            name: str,
            phone_number: int,
            email_adress: str | None = None,
        ):
        self.name = name
        self.phone_number = str(phone_number)
        self.email_asress = email_adress

    def generate_contact(self):
        return [self.name, self.phone_number, self.email_asress]
        