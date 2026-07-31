first = input("enter first name: ").strip()
last = input("enter last name:").strip()

username = f"{first[0]}{last}"
print(f"Your email is:{username.lower()}@university.co.za")