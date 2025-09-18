import random
import string

def generate_password(length=12):
    # Define character pools
    letters = string.ascii_letters   
    digits = string.digits           
    symbols = string.punctuation     

    # Combine all characters
    all_chars = letters + digits + symbols

    # Ensure password has at least 1 letter, 1 digit, 1 symbol
    password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(symbols),
    ]


    password += random.choices(all_chars, k=length - 3)

    # Shuffle so order is unpredictable
    random.shuffle(password)


    return "".join(password)


print("Generated Password:", generate_password(12))
