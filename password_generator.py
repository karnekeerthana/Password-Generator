
import random
import string

def generate_password(length):
    # Define characters
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    # Combine all characters
    all_characters = letters + numbers + symbols

    # Ensure password contains at least one of each type
    password = [
        random.choice(letters),
        random.choice(numbers),
        random.choice(symbols)
    ]

    # Generate remaining characters
    for i in range(length - 3):
        password.append(random.choice(all_characters))

    # Shuffle characters
    random.shuffle(password)

    # Convert list into string
    return ''.join(password)


# Main program
print("===== PASSWORD GENERATOR =====")

while True:
    try:
        length = int(input("\nEnter password length (minimum 3): "))

        if length < 3:
            print("Password length must be at least 3.")
            continue

        count = int(input("How many passwords do you want to generate? "))

        if count < 1:
            print("Please enter at least 1 password.")
            continue

        print("\nGenerated Passwords:")

        for i in range(count):
            password = generate_password(length)
            print(f"Password {i + 1}: {password}")

        choice = input("\nGenerate more passwords? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter valid numeric values.")
