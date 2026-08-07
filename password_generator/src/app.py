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
if "Pin" in password_type:
    password_length = col1.slider("Select password length:", 4, 10)
    password = PinGenerator(length=password_length)
    if col1.button("Generate password", key="pin_generate"):
        col1.code(password.generate(), language=None)

if "Random password" in password_type:
    password_length = col2.slider("Select password length:", 6, 12)
    include_numbers = col2.checkbox("Include numbers")
    include_symbols = col2.checkbox("Include symbols")
    password = RandomPassword(
        length=password_length,
        include_numbers=include_numbers,
        include_symbols=include_symbols
    )
    if col2.button("Generate password", key="random_generate"):
        col2.code(password.generate(), language=None)

def input_word():
    words = col3.text_input("Enter words with(_)", )
    if col3.button("enter words"):
        if len(words.split("_")) != 3:
            col3.write("words must be 3.")
        for i in words:
            if (i not in ascii_letters) and (i != '_'):
                col3.write("words must be letters with (_) seperator.")
                break
        else:
            return words.split("_")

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
        vocabulary = input_word()

    if col3.button("Generate password", key="memorable_generate"):
        password = MemorablePasswordGenerator(
            words_number=words_number,
            random_case=random_case,
            separator=separator,
            vocabulary=vocabulary
        )
        col3.code(password.generate(), language=None)
