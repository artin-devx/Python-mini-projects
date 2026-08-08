<img src="images/password_generator.png" width="1000">

# 🔐 Password Generator

A secure and customizable password generator built with **Python** and **Streamlit**.

This project provides three different password generation methods:

- **PIN Code** — Generates secure numeric PINs.
- **Random Password** — Generates random passwords using letters, with optional numbers and symbols.
- **Memorable Password** — Generates passwords from randomly selected words, with optional random capitalization and custom separators.

The project uses Python's `secrets` module for cryptographically secure random generation.

---

## ✨ Features

<img src="images/password-types.png">

### 🔢 PIN Generator

Generate secure numeric PIN codes with a configurable length.

- Minimum length: **4 digits**
- Uses `secrets.randbelow()` for secure random number generation.

Example:

```text
58321
```

---

### 🔑 Random Password Generator

Generate random passwords using:

- Uppercase letters
- Lowercase letters
- Optional numbers
- Optional symbols
- Configurable password length

Example:

```text
fT8@kL2#
```

The generator also guarantees that the generated password contains at least one character from every category selected by the user.

---

### 🧠 Memorable Password Generator

Generate passwords from randomly selected words.

Features include:

- Configurable number of words
- Random capitalization
- Custom separators
- Custom vocabulary
- Secure random word selection

Example:

```text
River_Moon_Coffee_Python_Cloud
```

You can also provide your own words through the Streamlit interface.

---

## 🛠️ Technologies

- **Python**
- **Streamlit**
- **NLTK**
- **pytest**
- **Git / GitHub**

Python's built-in `secrets` module is used instead of the standard `random` module for password generation.

---

## 📁 Project Structure

```text
password_generator/
│
├── images/
│   ├── download.jpg
│   ├──password_generator.jpg
│   └──password_types.png
│
├── src/
│   ├── main.py
│   └── app.py
│
├── tests/
│   ├──test_memorable_password.py
│   ├──test_pin_generator.py
│   └──test_random_password.py
│
├── requirements.txt
└── README.md
```

### Main files

**`src/main.py`**

Contains the password generator classes and the vocabulary loading functionality.

**`src/app.py`**

Contains the Streamlit user interface.

**`tests/`**

Contains automated tests for the password generator classes.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/artin-devx/Python-mini-projects.git
cd password_generator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🚀 Running the Application

Start the Streamlit application with:

```bash
streamlit run src/app.py
```

After running the command, Streamlit will provide a local URL where you can access the application.

---

## 🧪 Running Tests

The project uses `pytest` for testing.

Run all tests with:

```bash
pytest
```

---

## 🧩 How It Works

The project uses an abstract base class called `PasswordGenerator`.

```python
class PasswordGenerator(ABC):
    @abstractmethod
    def generate(self) -> str:
        ...
```

The three generators inherit from this class:

```text
PasswordGenerator
│
├── PinGenerator
├── RandomPassword
└── MemorablePasswordGenerator
```

This provides a common interface for all password generators while allowing each generator to implement its own generation logic.

---

## 🔒 Security

Password generation uses Python's `secrets` module:

```python
secrets.choice(...)
secrets.randbelow(...)
secrets.SystemRandom().sample(...)
```

The `secrets` module is designed for generating cryptographically strong random values and is more appropriate for password generation than the standard `random` module.

---

## 📚 Default Vocabulary

The memorable password generator uses the **NLTK words corpus** as its default vocabulary.

If the corpus is not available locally, the application attempts to download it automatically.

An internet connection may therefore be required the first time the default vocabulary is loaded.

A custom vocabulary can also be provided instead of using the default NLTK vocabulary.

---

## 🖥️ Application Preview

The Streamlit interface allows you to select one or more password types and configure their options independently.

For example:

```text
┌─────────────────────────────────────────────────────────┐
│                  Password Generator                     │
│                                                         │
│  Choose password types:                                 │
│  ☑ Pin        ☑ Random password       ☑ Memorable      │
│                                                         │
│  PIN              Random Password      Memorable        │
│  Length: 6        Length: 10           Words: 5         │
│  [Generate]       ☑ Numbers            ☑ Random case   │
│                   ☑ Symbols            Separator: _     │
│                   [Generate]           [Generate]       │
└─────────────────────────────────────────────────────────┘
```

---

## 🎯 Project Goals

This project was built to practice and demonstrate:

- Object-Oriented Programming
- Abstract Base Classes
- Inheritance
- Type hints
- Exception handling
- Secure random number generation
- Modular project structure
- Automated testing with pytest
- Streamlit application development
- Git and GitHub workflow

---

## 🔮 Possible Improvements

Some potential improvements for future versions:

- Add password strength estimation
- Add a copy-to-clipboard button
- Add password generation history
- Add more password generation strategies
- Improve custom vocabulary management
- Add more comprehensive test coverage
- Improve the Streamlit UI
- Package the project for easier installation

---

## 📄 License

This project is available under the **MIT License**.