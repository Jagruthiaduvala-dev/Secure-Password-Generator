import secrets
import string

def generate_secure_password(length=12, use_symbols=True, use_digits=True):
    # Define basic character set (letters)
    chars = string.ascii_letters
    if use_symbols:
        chars += string.punctuation
    if use_digits:
        chars += string.digits

    # Securely generate password
    password = ''.join(secrets.choice(chars) for _ in range(length))
    return password

# Interactive UI
print("--- Secure Password Generator ---")
length = int(input("Enter length: "))
include_sym = input("Include symbols? (y/n): ").lower() == 'y'

new_password = generate_secure_password(length, use_symbols=include_sym)
print(f"Generated Password: {new_password}")