class Contact():
    def __inti__(
            self,
            name: str,
            phone_number: int,
            email_adress: str | None = None,
        ):
        self.name = name
        self.phone_number = phone_number
        self.email_asress = email_adress
