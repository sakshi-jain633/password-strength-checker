import re  # Regular expressions module for pattern matching
# Password Strength Checker Program

# User input
password = input("Enter Password: ")

# Score to evaluate strength
score = 0

# Rule 1: Minimum length check (8+ characters)
if len(password) >= 8:
    score += 1

# Rule 2: Uppercase letter check (A-Z)
if re.search(r"[A-Z]", password):
    score += 1

# Rule 3: Lowercase letter check (a-z)
if re.search(r"[a-z]", password):
    score += 1

# Rule 4: Digit check (0-9)
if re.search(r"\d", password):
    score += 1

# Rule 5: Special character check
if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
    score += 1

# Result display
print("\nPassword Analysis Result:")

if score <= 2:
    print("Weak Password ❌")
elif score <= 4:
    print("Medium Password ⚠️")
else:
    print("Strong Password ✅")