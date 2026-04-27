import random
import string

def generate_password(length):
    letters = string.ascii_letters
    digits = string.digits
    symbols = string.punctuation

    all_chars = letters + digits + symbols

    password = ''.join(random.choice(all_chars) for i in range(length))
    return password

print("=== Password Generator ===")
length = int(input("Enter password length: "))

password = generate_password(length)

print("Generated Password:", password)