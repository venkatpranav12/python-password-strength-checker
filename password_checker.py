
import getpass
import string

print("=" * 40)
print("PASSWORD STRENGTH CHECKER")
print("=" * 40)

common_passwords = [
    "123456",
    "password",
    "12345678",
    "qwerty",
    "admin",
    "welcome"
]

password = getpass.getpass("Enter your password: ")

score = 0

print("\nPassword Analysis:")

checks = [
    ("At least 12 characters", len(password) >= 12),
    ("Uppercase letters", any(c.isupper() for c in password)),
    ("Lowercase letters", any(c.islower() for c in password)),
    ("Numbers", any(c.isdigit() for c in password)),
    ("Special characters", any(c in string.punctuation for c in password))
]

for name, passed in checks:
    if passed:
        print("[✓]", name)
        score += 1
    else:
        print("[X]", name)

if password.lower() in common_passwords:
    score = 0
    print("\nCommon weak password detected!")

print("\nScore:", score, "/5")

if password.lower() in common_passwords or len(password) < 8:
    print("Strength: VERY WEAK")
elif score == 5:
    print("Strength: STRONG")
elif score >= 3:
    print("Strength: MEDIUM")
else:
    print("Strength: WEAK")

print("\nKeep your password secure!")
