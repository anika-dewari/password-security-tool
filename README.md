# 🔐 Password Security Tool

A Python-based cybersecurity application that demonstrates important concepts related to **password security, cryptographic hashing, salting, password verification, dictionary attacks, and password strength analysis**.

The project provides an interactive graphical user interface (GUI) built using **Tkinter**, making it easy to demonstrate password-security concepts without requiring a command-line interface.

---

## 📌 Project Overview

Passwords are one of the most common targets in cybersecurity attacks. Storing passwords directly in plaintext is extremely insecure because anyone who gains access to the database can immediately see the users' passwords.

This project demonstrates how password security mechanisms work by providing:

* SHA-256 password hashing
* Password verification using hashes
* Dictionary attack simulation
* Salted password hashing
* Password strength analysis
* Hash comparison and avalanche-effect demonstration

The project is intended for **educational and cybersecurity-learning purposes**.

---

## 🎯 Objectives

The main objectives of this project are:

1. Understand how cryptographic hashing works.
2. Demonstrate SHA-256 password hashing.
3. Understand how password verification can be performed using hashes.
4. Demonstrate how dictionary attacks work against weak passwords.
5. Understand the purpose of password salting.
6. Demonstrate the avalanche effect of cryptographic hash functions.
7. Analyze password strength using basic complexity rules.
8. Provide an easy-to-use graphical interface for demonstrating these concepts.

---

## 🛠️ Technologies Used

| Technology | Purpose                       |
| ---------- | ----------------------------- |
| Python     | Core programming language     |
| Tkinter    | Graphical User Interface      |
| hashlib    | SHA-256 hashing               |
| secrets    | Secure random salt generation |
| string     | Password character analysis   |
| os         | File and system operations    |

No external Python packages are required.

---

## 🖥️ Features

### 1. SHA-256 Password Hashing

Converts a plaintext password into a SHA-256 hash.

Example:

```text
Password
   ↓
SHA-256
   ↓
64-character hexadecimal hash
```

The application does not attempt to decrypt the hash because cryptographic hashing is designed to be a one-way process.

---

### 2. Password Verification

The application demonstrates how password verification can be performed by:

1. Hashing the stored password.
2. Hashing the password entered by the user.
3. Comparing the two hashes.

```text
Stored Password
       ↓
     SHA-256
       ↓
 Stored Hash
       │
       │ Compare
       ↓
Entered Password
       ↓
     SHA-256
       ↓
 Entered Hash
```

If both hashes match, the password is considered correct.

---

### 3. Dictionary Attack Simulation

The application can simulate a dictionary attack against a SHA-256 hash.

A local wordlist is used containing common passwords.

For every candidate password:

```text
Candidate Password
       ↓
    SHA-256
       ↓
Compare with Target Hash
       ↓
    Match?
   /      \
 YES       NO
 ↓          ↓
Found      Continue
```

For example:

```text
123456       ❌
password     ❌
admin        ❌
hello        ❌
hello123     ✅
```

This demonstrates why weak and commonly used passwords are vulnerable to password-guessing attacks.

> **Important:** The dictionary attack feature should only be used with hashes and systems that you own or have explicit permission to test.

---

### 4. Salted Password Hashing

A salt is a random value added to a password before hashing.

Without a salt:

```text
Password
   ↓
SHA-256
   ↓
Hash
```

With a salt:

```text
Password + Random Salt
          ↓
       SHA-256
          ↓
         Hash
```

The application generates a cryptographically secure random salt using Python's `secrets` module.

Using a unique salt helps prevent attackers from efficiently using precomputed hash tables and ensures that identical passwords do not necessarily have identical stored hash values.

---

### 5. Password Strength Analyzer

The application analyzes a password using basic complexity criteria:

* Minimum length
* Lowercase characters
* Uppercase characters
* Numbers
* Special characters

The password is classified as:

```text
WEAK
MEDIUM
STRONG
```

The application also provides suggestions for improving weak passwords.

---

### 6. Hash Comparison

This feature demonstrates the **avalanche effect**.

A small change in the input password produces a substantially different cryptographic hash.

Example:

```text
Password 1:
hello123

Password 2:
hello124
```

Although the two passwords differ by only one character, their SHA-256 hashes will be completely different.

---

## 📂 Project Structure

```text
PasswordSecurityTool/
│
├── main.py
│
├── wordlist.txt
│
└── README.md
```

### `main.py`

Contains the complete Python application, including:

* GUI
* Hashing functions
* Password verification
* Dictionary attack
* Salt generation
* Password-strength analysis
* Hash comparison

### `wordlist.txt`

Contains sample passwords used for the dictionary attack demonstration.

Example:

```text
123456
password
admin
hello
hello123
qwerty
welcome
test123
```

---

## ⚙️ Requirements

### Software

* Python 3.8 or higher
* Windows / Linux / macOS

### Python Libraries

The project uses only Python standard libraries:

```text
tkinter
hashlib
secrets
string
os
```

Therefore, no `pip install` command is required.

---

## 🚀 Installation and Setup

### Step 1: Install Python

Download and install Python from the official Python website if it is not already installed.

Verify the installation:

```bash
python --version
```

or:

```bash
python3 --version
```

---

### Step 2: Clone or Download the Project

Place the project files in a directory:

```text
PasswordSecurityTool/
```

Make sure both files are present:

```text
main.py
wordlist.txt
```

---

### Step 3: Run the Application

Open a terminal inside the project directory.

Run:

```bash
python main.py
```

The graphical interface should open automatically.

---

## 🧪 Testing the Application

### Test 1 — SHA-256 Hashing

1. Open the application.
2. Select **SHA-256 Hash**.
3. Enter:

```text
hello123
```

4. Click **Generate SHA-256 Hash**.
5. Verify that a 64-character hexadecimal hash is displayed.

---

### Test 2 — Password Verification

1. Select **Verify Password**.
2. Enter a stored password:

```text
hello123
```

3. Enter the same password for verification.
4. The application should display:

```text
✓ PASSWORD VERIFIED
```

Try entering a different password.

The application should display:

```text
✗ PASSWORD INCORRECT
```

---

### Test 3 — Dictionary Attack

First generate the SHA-256 hash of:

```text
hello123
```

Then:

1. Open **Dictionary Attack**.
2. Enter the generated hash.
3. Enter:

```text
wordlist.txt
```

4. Start the attack.

If `hello123` exists in the wordlist, the application should eventually display:

```text
✓ PASSWORD FOUND!
Password: hello123
```

---

### Test 4 — Salted Hashing

1. Select **Salted Hash**.
2. Enter:

```text
hello123
```

3. Generate the salted hash.
4. Repeat the process with the same password.

The generated salts and hashes should be different.

This demonstrates the purpose of random salts.

---

### Test 5 — Password Strength

Try passwords such as:

```text
password
```

and:

```text
A@VeryStrongPassword123!
```

Compare their strength classifications and recommendations.

---

### Test 6 — Hash Comparison

Enter:

```text
hello123
```

and:

```text
hello124
```

Compare the resulting hashes.

The hashes should be completely different despite the passwords differing by only one character.

---

## 🔒 Security Concepts Demonstrated

This project demonstrates several important cybersecurity concepts:

### Cryptographic Hashing

A hash function converts input data into a fixed-length output.

For SHA-256:

```text
Input → SHA-256 → 256-bit hash
```

The hexadecimal representation contains 64 characters.

---

### One-Way Function

Hashing is designed to be computationally infeasible to reverse directly.

Therefore:

```text
Password → Hash
```

is easy to calculate, while:

```text
Hash → Original Password
```

cannot simply be performed through decryption.

---

### Salting

A salt is random data added to a password before hashing.

```text
Hash = SHA-256(Salt + Password)
```

Salts help protect against precomputed password-hash lookup attacks.

---

### Dictionary Attack

A dictionary attack attempts passwords from a predefined list.

```text
Candidate 1 → Hash → Compare
Candidate 2 → Hash → Compare
Candidate 3 → Hash → Compare
...
```

Weak passwords that appear in common wordlists can therefore be discovered quickly.

---

### Avalanche Effect

A cryptographic hash function should produce a substantially different output even when the input changes slightly.

```text
hello123
   ↓
Hash A

hello124
   ↓
Hash B
```

Hash A and Hash B should be completely different.

---

## ⚠️ Important Security Consideration

This project uses **SHA-256 for educational demonstration**.

SHA-256 is a general-purpose cryptographic hash function and is very fast. That speed is useful for many applications, but it is **not desirable for production password storage**, because attackers can test large numbers of guesses quickly.

Real-world password storage should use a dedicated password-hashing algorithm such as:

* Argon2id
* bcrypt
* scrypt

These algorithms are specifically designed to make password guessing more expensive.

---

## 🚧 Limitations

The current implementation has several limitations:

1. SHA-256 is used for educational purposes rather than production password storage.
2. The password-strength checker uses basic rules and is not a complete password-security assessment.
3. The dictionary attack depends entirely on the quality of the supplied wordlist.
4. The project does not use a database.
5. Passwords are handled locally and are not part of a production authentication system.
6. The GUI is designed as an educational demonstration rather than an enterprise security product.

---

## 🔮 Future Enhancements

The project can be extended with:

* Argon2id/bcrypt password hashing
* SQLite database integration
* User registration and login
* Secure password storage
* Password breach checking
* Larger password dictionaries
* Password entropy calculation
* Graphical password-security statistics
* Login attempt monitoring
* Account lockout simulation
* Exportable security reports
* Multi-user authentication
* Dark/light theme support

---

## 🎓 Educational Use

This project is intended for:

* Cybersecurity students
* Ethical hacking demonstrations
* Cryptography learning
* Password-security education
* College cybersecurity projects
* Understanding password attacks and defenses

All password-cracking functionality should be used only against passwords and hashes created by you or systems for which you have explicit authorization.

---

## 👩‍💻 Author

**Anika Dewari**

B.Tech Computer Science & Engineering
Cybersecurity Specialization

---

## 📜 License

This project is intended for educational purposes.

Use the security-testing functionality responsibly and only on systems, passwords, and data for which you have permission.
