def generate_username(full_name, birth_year):
    name = full_name.replace(" ", "").lower()
    year = str(birth_year)[-2:]
    username = name[:3] + year
    return username

full_name = input("Enter your full name: ")
birth_year = input("Enter your birth year: ")

username = generate_username(full_name, birth_year)

print("Generated username:", username)