import random
import string

def generate_password(length):
    # Define possible characters for the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Generate password by randomly choosing characters
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

# Step 1: Ask the user for desired password length
length = int(input("Enter the desired password length: "))

# Step 2: Generate the password
password = generate_password(length)

# Step 3: Display the password
print("Your generated password is:", password)
