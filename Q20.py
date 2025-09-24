 #20.Mini project :
 #Problem Statement : Password Generator
import random
import string

def generate_password(user_input):
    try:
        words = user_input.split()
        if not words:
            raise ValueError("Please enter at least one word.")

        # Select 3 random words
        selected_words = random.sample(words, min(3, len(words)))
        selected_words = [word.capitalize() for word in selected_words]

        # Add random digits and special chr
        digits = ''.join(random.choices(string.digits, k=3))
        specials = ''.join(random.choices("!@#$%^&*()", k=2))

        # Combine and shuffle
        raw_password = ''.join(selected_words) + digits + specials
        password_list = list(raw_password)
        random.shuffle(password_list)
        password = ''.join(password_list)

        if len(password) < 8:
            raise ValueError("Generated password is too short. Try entering more words.")

        return password

    except Exception as e:
        print(f"Error: {e}")
        return None


try:
    user_id = input("Enter user ID: ")
    name = input("Enter your name: ")
    user_input = input("Enter a few words to base your password on: ")

    password = generate_password(user_input)
    if password:
        user_details = (user_id, name, password)
        print("\n User created successfully!")
        print(f"User ID: {user_details[0]}")
        print(f"Name: {user_details[1]}")
        print(f"Password: {user_details[2]}")
    else:
        print(" Failed to generate a valid password.")

except Exception as e:
    print(f"Unexpected error: {e}")
