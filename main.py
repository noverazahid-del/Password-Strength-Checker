import string

password = input("Enter a password: ")

score = 0

# Check length
if len(password) >= 8:
    score += 1

# Check uppercase
if any(char.isupper() for char in password):
    score += 1

# Check lowercase
if any(char.islower() for char in password):
    score += 1

# Check digit
if any(char.isdigit() for char in password):
    score += 1

# Check special character
if any(char in string.punctuation for char in password):
    score += 1

print("\nPassword Analysis")

if len(password) >= 8:
    print("Length requirement met")
else:
    print("Password should be at least 8 characters")

if any(char.isupper() for char in password):
    print("Contains uppercase letter")
else:
    print("Missing uppercase letter")

if any(char.islower() for char in password):
    print("Contains lowercase letter")
else:
    print("Missing lowercase letter")

if any(char.isdigit() for char in password):
    print("Contains a number")
else:
    print("Missing a number")

if any(char in string.punctuation for char in password):
    print("Contains special character")
else:
    print("Missing special character")

if score <= 2:
    print("\nPassword Strength: Weak")
elif score <= 4:
    print("\nPassword Strength: Medium")
else:
    print("\nPassword Strength: Strong")
    