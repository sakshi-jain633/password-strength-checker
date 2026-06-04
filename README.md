# 🔐 Password Strength Checker

## 📌 Project Description
This project is a simple Python program that checks the strength of a password based on different security rules like length, uppercase letters, lowercase letters, numbers, and special characters. It helps users understand how secure their passwords are.

---

## 👨‍💻 Internship Details
- Internship Provider: CodTech IT Solutions  
- Domain: Cybersecurity & Ethical Hacking  
- Project Type: Password Strength Checker  
- Intern ID: CITS2989 

---

## 🚀 Features
- Checks minimum length (8+ characters)
- Checks uppercase letters (A-Z)
- Checks lowercase letters (a-z)
- Checks digits (0-9)
- Checks special characters
- Gives final result: Weak / Medium / Strong

---

## 🛠️ Technologies Used
- Python 3
- Regular Expressions (re module)

---

## 💻 Python Code

```python
import re

def check_password_strength(password):
    length_error = len(password) < 8
    uppercase_error = re.search(r"[A-Z]", password) is None
    lowercase_error = re.search(r"[a-z]", password) is None
    digit_error = re.search(r"[0-9]", password) is None
    special_error = re.search(r"[@$!%*?&]", password) is None

    errors = [length_error, uppercase_error, lowercase_error, digit_error, special_error]
    score = errors.count(False)

    if score <= 2:
        return "Weak Password ❌"
    elif score == 3 or score == 4:
        return "Medium Password ⚠️"
    else:
        return "Strong Password ✅"

password = input("Enter your password: ")
print(check_password_strength(password))
