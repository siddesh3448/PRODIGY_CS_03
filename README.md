# Password Complexity Checker
### 🎓 Prodigy InfoTech Cyber Security Internship — Task 03

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Internship](https://img.shields.io/badge/Prodigy--InfoTech-Cyber--Security-purple.svg)](https://prodigyinfotech.dev/)

---

## 1. Overview
This repository contains a professional, highly interactive, and structurally modular **Password Complexity Checker** written in Python 3. It was developed as **Task 03** of the **Prodigy InfoTech Cyber Security Internship**.

In the landscape of cyber security, passwords are the first line of defense against unauthorized access. This tool evaluates the cryptographic strength of a user-entered password by analyzing key complexity parameters, checking for obvious repeating patterns, and grading the password's overall vulnerability. If a password is found to be weak or moderate, the program offers detailed improvement recommendations to maximize protection.

---

## 2. Features
* **Multi-Parameter Complexity Evaluation**: Checks password length and scans for the presence of uppercase letters, lowercase letters, numbers, and special symbols.
* **Obvious Pattern Detection**: Downgrades passwords that contain sequential characters or repeating patterns (such as consecutive characters like `aaa` or repeating substrings like `abcabc`), ensuring maximum entropy.
* **Secure Console Input**: Uses Python's standard library `getpass` to mask inputs while typing, preventing "shoulder surfing" in terminal sessions.
* **Color-Coded Strength Grading**: Leverages the `colorama` library to output readable, color-coded results:
  * <span style="color:red">**WEAK**</span> (Red): Short length or missing multiple character categories.
  * <span style="color:yellow">**MODERATE**</span> (Yellow): Meets baseline length of 8 with at least 3 categories.
  * <span style="color:green">**STRONG**</span> (Green): Minimum length of 10 with all character categories present.
  * <span style="color:cyan">**VERY STRONG**</span> (Cyan): Minimum length of 14, all categories present, and no repeating patterns.
* **Actionable Security Suggestions**: Provides a numbered list of suggestions indicating precisely what parameters are missing or how to strengthen the password.
* **Continuous Interactive Loop**: Allows testing multiple passwords in a single session with a clean, crash-proof menu flow.
* **Modular Project Structure**: Fully separates CLI rendering (`main.py`) from cryptographic logic and helper functions (`src/password_checker.py`).
* **Robust Exception Handling**: Gracefully handles unexpected user exits, keyboard interrupts (`Ctrl+C`), or input errors without terminating abruptly.

---

## 3. Technologies Used
* **Python 3.8+**: Language of implementation for logic and console loop.
* **Colorama (v0.4.6)**: Third-party library for injecting ANSI colors into stdout streams.
* **Getpass (Standard Library)**: Used to fetch input from console without echoing typed keys.

---

## 4. Folder Structure
```text
PRODIGY_CS_03/
│
├── assets/
├── screenshots/
│   ├── weak_password.png
│   ├── strong_password.png
│   └── code_screenshot.png
│
├── src/
│   ├── __init__.py
│   └── password_checker.py
│
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

---

## 5. Installation Steps

### Prerequisites
Make sure **Python 3** is installed on your local machine.

### 1. Clone the Project
Open a command prompt or terminal and run:
```bash
git clone https://github.com/siddesh3448/PRODIGY_CS_03.git
cd PRODIGY_CS_03
```

### 2. Set Up a Virtual Environment (Recommended)
Isolate dependencies from your global python configuration:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
Install the required packages listed in `requirements.txt`:
```bash
pip install -r requirements.txt
```

---

## 6. How to Run
Run the main script from the root directory:
```bash
python main.py
```

---

## 7. Example Output
Below are command-line logs illustrating password evaluations:

### Case 1: Evaluating a Weak Password
```text
============================================================

      PRODIGY INFO TECH - CYBER SECURITY INTERNSHIP

      Task PRODIGY_CS_03:
      Password Complexity Checker

============================================================

Enter a password to evaluate its strength.
(Note: Input will be masked / hidden while typing for security)
Enter password: 

==================================================

PASSWORD COMPLEXITY CHECKER

==================================================

Password Length : 5
Uppercase       : No
Lowercase       : Yes
Numbers         : No
Special Chars   : No
Strength Score  : 1/5
Password Rating : WEAK

==================================================

Suggestions to improve your password:
  1. Increase password length to at least 8 characters (ideally 14+ for maximum security).
  2. Add at least one uppercase letter (A-Z).
  3. Add at least one numeric digit (0-9).
  4. Add at least one special symbol (e.g., !, @, #, $, %, etc.).

Would you like to check another password? (y/n): 
```

### Case 2: Evaluating a Very Strong Password
```text
Enter password: 

==================================================

PASSWORD COMPLEXITY CHECKER

==================================================

Password Length : 26
Uppercase       : Yes
Lowercase       : Yes
Numbers         : Yes
Special Chars   : Yes
Strength Score  : 5/5
Password Rating : VERY STRONG

==================================================

Excellent! Your password meets all security criteria and has no repeating patterns.

Would you like to check another password? (y/n): n

Exiting Password Complexity Checker. Stay secure!
```

---

## 8. Project Screenshots

### Weak Password Evaluation
![Weak Password](screenshots/weak_password.png)

### Very Strong Password Evaluation
![Very Strong Password](screenshots/strong_password.png)

### Project Code Structure
![Project Code](screenshots/code_screenshot.png)

---

## 9. Learning Outcomes
Developing this project provided valuable experience in:
* **Password Entropy Analysis**: Understanding the mathematical logic of password safety boundaries, and how varying combinations of characters affect brute-force cracking difficulty.
* **Obvious Pattern Mitigation**: Implementing check algorithms to trace duplicate letter runs (consecutive sequences) and duplicate substrings, which standard dictionary/brute-force tools target.
* **Secure CLI Construction**: Utilizing `getpass` console controls to safely hide sensitive credentials from command lines.
* **Modular Development**: Establishing proper packages and folder structure in Python for cleaner maintenance.
* **ANSI Color Formats**: Leveraging color configurations to design clear, highly-readable security diagnostics.

---

## 10. Future Improvements
* **Dictionary Attack Verification**: Integrate a local checker to cross-reference entries against databases of known compromised credentials (e.g., the RockYou dataset).
* **Cryptographically Secure Generator**: Add a feature to generate high-entropy, randomized passwords of customizable configurations.
* **Estimated Cracking Time**: Implement time-to-crack math calculations based on average dictionary or brute force hardware capabilities.
* **Dynamic GUI**: Build a desktop dashboard application utilizing PyQt or Tkinter.

---

## 11. Author Information
* **Name**: Siddesh Mallinath Mange
* **Role**: Cyber Security Intern at Prodigy InfoTech
* **LinkedIn**: https://www.linkedin.com/in/siddesh-mallinath-mange-a44689351/
* **GitHub**: https://github.com/siddesh3448

---

## 12. License & Citation
This project is licensed under the MIT License. Feel free to copy, modify, and distribute it for learning purposes.

If you are using this code for your Prodigy InfoTech internship submission, make sure to read the explanations inside the source comments to fully understand the logic!
