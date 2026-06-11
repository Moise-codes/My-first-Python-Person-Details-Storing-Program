def get_person_info():
    name = input("Enter your name: ")
    age = input("Enter your age: ")
    occupation = input("Enter your occupation (press Enter to skip): ")

    # Default occupation to None if user skips
    if occupation.strip() == "":
        occupation = None

    return name, age, occupation


def display_person_info(name, age, occupation=None):
    print("\n--- Person Information ---")
    print("Name:", name)
    print("Age:", age)

    if occupation:
        print("Occupation:", occupation)
    else:
        print("Occupation: None")


# Main program
name, age, occupation = get_person_info()
display_person_info(name, age, occupation)