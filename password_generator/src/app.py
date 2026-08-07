from string import ascii_letters
import streamlit as st

from src.main import (
    PinGenerator,
    RandomPassword,
    MemorablePasswordGenerator
)

st.title("Password Generator")

password_type = st.multiselect(
    "Choose a password type:",
    ["Pin", "Random password", "Memorable password"]
)

col1, col2, col3 = st.columns(3)

def pin_generator(password_length, container):
    if container.button("Generate password", key="pin_generate"):
        password = PinGenerator(length=password_length)
        container.code(password.generate(), language=None)

def random_password_generator(password_length, include_numbers, include_symbols, container):
    password = RandomPassword(
        length=password_length,
        include_numbers=include_numbers,
        include_symbols=include_symbols
    )
    if container.button("Generate password", key="random_generate"):
        container.code(password.generate(), language=None)

def input_word(words_number):
    words = col3.text_input("Enter words with(_)")
    if words == "":
        return "empty"
    
    for i in words:
        if (i not in ascii_letters) and (i != '_'):
            col3.write("words must be letters with (_) seperator.")
            return "empty"
    if len([word for word in words.split("_") if word != ""]) != words_number:
        col3.write(f"words must be {words_number}.")
        return "empty"
    else:
        return words.split("_")

def memorabal_password_generator(words_number, random_case, separator, vocabulary, container):

    if container.button("Generate password", key="memorable_generate"):
        password = MemorablePasswordGenerator(
            words_number=words_number,
            random_case=random_case,
            separator=separator,
            vocabulary=vocabulary
        )
        col3.code(password.generate(), language=None)

def run_app():
    if "Pin" in password_type:
        password_length = col1.slider("Select password length:", 4, 10)
        pin_generator(password_length=password_length, container=col1)

    if "Random password" in password_type:
        password_length = col2.slider("Select password length:", 6, 12)
        include_numbers = col2.checkbox("Include numbers")
        include_symbols = col2.checkbox("Include symbols")
        random_password_generator(
            password_length=password_length,
            include_numbers=include_numbers,
            include_symbols=include_symbols,
            container=col2
        )
        
    if "Memorable password" in password_type:
        words_number = col3.slider("Choose number of words:", 3, 9)
        random_case = col3.checkbox("Random capitalization")
        separator = col3.selectbox(
            "choose or enter a separator",
            ['', '-', '_', '/', '@', '#'],
            accept_new_options=True
        )
        vocabulary = None
        if col3.checkbox("user words"):
            vocabulary = input_word(words_number=words_number)
            if vocabulary == "empty":
                return
            memorabal_password_generator(
                words_number=words_number,
                random_case=random_case,
                separator=separator,
                vocabulary=vocabulary,
                container=col3
            )

        else:
            memorabal_password_generator(
                words_number=words_number,
                random_case=random_case,
                separator=separator,
                vocabulary=vocabulary,
                container=col3
            )

if __name__ == "__main__":
    run_app()
