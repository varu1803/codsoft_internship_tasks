import random
import string

# Password Generator Program
print("Welcome to the Password Generator!")

# Ask user for password length
length = int(input("Enter the desired password length: "))

# Define possible characters
letters = string.ascii_letters   # a-z and A-Z
numbers = string.digits          # 0-9
symbols = string.punctuation     # special characters

# Combine all characters
all_characters = letters + numbers + symbols

# Generate password
password = "".join(random.choice(all_characters) for _ in range(length))

# Display the generated password
print("\nYour generated password is:")
print(password)
