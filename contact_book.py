contacts = []
def add_contact():
    name = input("add name: ")
    phone = input("add phone number: ")
    email = input("add email address: ")

    contact = {
        "name": name,
        "phone": phone,
        "email": email
    }
    contacts.append(contact)
    print("contact added")
def search_contact():
    search_name = input("Enter name to search: ")

    found = False 

    for contact in contacts:
        if contact["name"] == search_name:
            print(contact)
            found = True
            break
    if found == False:
        print("Contact not found")

def delete_contact():
    delete_name = input("enter name to delete: ")
    for contact in contacts:
        if contact["name"] == delete_name:
            contacts.remove(contact)
            break

def view_all():
    for contact in contacts:
        print(f"name: {contact['name']}")
        print(f"phone: {contact['phone']}")
        print(f"email: {contact['email']}")   
        print("=" * 30)

while True:
    print("\nContact Book")
    print("1=Add")
    print("2=Search")
    print("3=Delete")
    print("4=View")
    print("5=Exit")

    choice = input("Choose an option: ")
    if choice == "1":
        add_contact()
    elif choice == "2":
        search_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        view_all()
    elif choice == "5":
        print("Goodbye!")
        
    else:
        print("Invalid choice!")  
        break  