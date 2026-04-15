import random
import string

# Take input
length = int(input("Enter password length: "))

use_letters = input("Include letters? (y/n): ").lower()
use_numbers = input("Include numbers? (y/n): ").lower()
use_symbols = input("Include symbols? (y/n): ").lower()

# Create character pool
characters = ""

if use_letters == 'y':
    characters += string.ascii_letters

if use_numbers == 'y':
    characters += string.digits

if use_symbols == 'y':
    characters += string.punctuation

# Check if empty
if characters == "":
    print("Error: No character types selected!")
    exit()

# Generate password
password = ""

for i in range(length):
    password += random.choice(characters)

# Output
print("\nGenerated Password:", password)