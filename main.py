import random

# Define the character sets
uppercase_letters = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
lowercase_letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

# Initialize the password manager
password_manager = []

def generate_password():
    # Ask for password length
    password_length = int(input("Enter the password length: "))

    # Ask for character set options
    use_uppercase = input("Include uppercase letters? (yes/no): ").lower() == "yes"
    use_lowercase = input("Include lowercase letters? (yes/no): ").lower() == "yes"
    use_numbers = input("Include numbers? (yes/no): ").lower() == "yes"
    use_symbols = input("Include symbols? (yes/no): ").lower() == "yes"

    # Create a list of chosen character sets
    character_sets = []
    if use_uppercase:
        character_sets.append(uppercase_letters)
    if use_lowercase:
        character_sets.append(lowercase_letters)
    if use_numbers:
        character_sets.append(numbers)
    if use_symbols:
        character_sets.append(symbols)

    # Generate the password
    password = ""
    for i in range(password_length):
        # Choose a random character set
        character_set = random.choice(character_sets)
        # Choose a random character from the set
        password += random.choice(character_set)

    return password

def save_password(password):
    # Ask for a name for the password
    password_name = input("Enter a name for the password: ")
    # Add the password to the password manager
    password_manager.append({"name": password_name, "password": password})
    print("Password saved!")

def delete_password(password_name):
    # Find the index of the password to delete
    index_to_delete = None
    for i, password in enumerate(password_manager):
        if password["name"] == password_name:
            index_to_delete = i
            break
    if index_to_delete is not None:
        # Delete the password from the password manager
        del password_manager[index_to_delete]
        print("Password deleted!")
    else:
        print("Password not found.")

def view_passwords():
    # Print out all the saved passwords
    if password_manager:
        for i, password in enumerate(password_manager):
            print(f"{i+1}. {password['name']}: {password['password']}")
        while True:
            print("\n1. Delete a password")
            print("2. Go back to main menu")
            choice = input("Choose an option: ")
            if choice == "1":
                password_name = input("Enter the name of the password to delete: ")
                delete_password(password_name)
                view_passwords()
            elif choice == "2":
                break
            else:
                print("Invalid choice. Please try again.")
    else:
        print("No saved passwords.")

def main():
    while True:
        print("1. Generate a password")
        print("2. Save a password")
        print("3. View saved passwords")
        print("4. Quit")
        choice = input("Choose an option: ")
        if choice == "1":
            password = generate_password()
            print(f"Generated password: {password}")
        elif choice == "2":
            password = generate_password()
            save_password(password)
        elif choice == "3":
            view_passwords()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

main()