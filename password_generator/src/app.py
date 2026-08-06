import streamlit as st

from src.main import PinGenerator, RandomPassword, MemorablePasswordGenerator

st.title("Password Generator")

password_type = st.multiselect(
    "Choose password type:",
    ["PinCode", "Random password", "Memmorable password"]
)

col1, col2, col3 = st.columns(3)
if "PinCode" in password_type:
    password_length = col1.slider("Choose password length:", 4, 10)
    password = PinGenerator(length=password_length)
    col1.code(password.generate())

if "Random password" in password_type:
    password_length = col2.slider("Choose password length:", 6, 12)
    include_number = col2.checkbox("Include number")
    includ_symboles = col2.checkbox("include symboles")
    password = RandomPassword(
        length=password_length,
        include_numbers=include_number,
        include_symbols=includ_symboles
    )
    col2.code(password.generate())

if "Memmorable password" in password_type:
    words_number = col3.slider("Choose number of words:", 3, 9)
    random_case = col3.checkbox("Random capitalize")
    separator = col3.selectbox(
        "choose seperator or write what you want:",
        ['', '-', '_', '/', '@', '#'],
        accept_new_options=True
    )
    password = MemorablePasswordGenerator(
        words_number=words_number,
        random_case=random_case,
        separator=separator,
        vocabulary=None
    )
    col3.code(password.generate())
