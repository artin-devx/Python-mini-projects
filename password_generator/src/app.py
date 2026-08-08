from string import ascii_letters

import streamlit as st

from src.main import (
    PinGenerator,
    RandomPassword,
    MemorablePasswordGenerator
)


st.image("./images/download.jpg", width=1000)
st.title("Password Generator", text_alignment="center")
st.write(
    (
        "in here you can generate a password like "
        "Pin Code, Random Password, Memorable Password."
    )
)

password_types = st.multiselect(
    "Choose password types:",
    ["Pin", "Random password", "Memorable password"]
)

col1, col2, col3 = st.columns(3)

def pin_generator(password_length, container):
    """Generate and display a PIN password."""

    if container.button("Generate password", key="pin_generate"):
        password = PinGenerator(length=password_length)
        container.code(password.generate(), language=None)

def random_password_generator(
        password_length,
        include_numbers,
        include_symbols,
        container
    ):
    """Generate and display a random password."""
    password = RandomPassword(
        length=password_length,
        include_numbers=include_numbers,
        include_symbols=include_symbols
    )

    if container.button("Generate password", key="random_generate"):
        container.code(password.generate(), language=None)

def get_user_words(words_number, container):
    """Get and validate a list of words entered by the user."""
    words = container.text_input("Enter words separated by '_':")

    if words == "":
        return None
    
    for char in words:
        if (char not in ascii_letters) and (char != '_'):
            container.write("Words must contain only letters and '_' as the separator.")
            return None

    if (
        (len([word for word in words.split("_") if word != ""]) != words_number)
         or (words.count("_") != words_number - 1)
    ):
        container.write(f"Please enter {words_number} words.")
        return None

    return words.split("_")

def memorable_password_generator(
        words_number,
        random_case,
        separator,
        vocabulary,
        container
    ):
    """Generate and display a memorable password."""
    if container.button("Generate password", key="memorable_generate"):
        password = MemorablePasswordGenerator(
            words_number=words_number,
            random_case=random_case,
            separator=separator,
            vocabulary=vocabulary
        )
        container.code(password.generate(), language=None)

def run_app():
    """Run the Streamlit password generator application."""
    if "Pin" in password_types:
        password_length = col1.slider("Select password length:", 4, 10)
        pin_generator(password_length=password_length, container=col1)

    if "Random password" in password_types:
        password_length = col2.slider("Select password length:", 6, 12)
        include_numbers = col2.checkbox("Include numbers")
        include_symbols = col2.checkbox("Include symbols")
        random_password_generator(
            password_length=password_length,
            include_numbers=include_numbers,
            include_symbols=include_symbols,
            container=col2
        )
        
    if "Memorable password" in password_types:
        words_number = col3.slider(
            "Choose number of words:",
            min_value=3,
            max_value=9
        )
        random_case = col3.checkbox("Random capitalization")
        separator = col3.selectbox(
            "Choose or enter a separator:",
            ['', '-', '_', '/', '@', '#'],
            accept_new_options=True
        )
        vocabulary = None
        if col3.checkbox("Use custom words"):
            vocabulary = get_user_words(
                words_number=words_number,
                container=col3
            )
            if vocabulary is None:
                return

        memorable_password_generator(
            words_number=words_number,
            random_case=random_case,
            separator=separator,
            vocabulary=vocabulary,
            container=col3
        )

if __name__ == "__main__":
    run_app()
