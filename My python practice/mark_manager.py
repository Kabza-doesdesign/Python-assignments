students = [
    {
        "name": "Mbuso",
        "mark": 65
    },
    {
        "name": "Mbu",
        "mark": 50
    },
    {
        "name": "Michael",
        "mark": 86
    }
]

def add_student(name, mark):
    new_student = {
        "name": name,
        "mark": mark
    }
    for student in students:
        if student ["name"] == name:
            print("Student already exists!")
            return
    students.append(new_student)
    print("Student added successfully!")

def search_student(name):
    found = False
    for student in students:
        if student["name"].lower() == name.lower():
            print(f"Student found: {student['name']}\n mark: {student['mark']}")
            found = True
            return
    if not found:
        print("Student not found")  

def mark_update(name, new_mark):
    found = False
    for student in students:
        if student["name"] == name:
            student["mark"] = new_mark
            found = True
            print("Mark updated successfully.")
            return
    if not found:
        print(f"Student {name} not found.")

def delete_student(name):
    for student in students:
        if student["name"] == name:
            students.remove(student)
            print(f"Student {name} deleted successfully.")
            return  
    print("Student not found.")

def view_all_students():
    for student in students:
        print(f"name: {student['name']}")
        print (f"mark: {student['mark']}")
        print("=" *40)

def class_average():
    if not students :
        print("no students found!") 
        return
    Total = 0
    for student in students:
        Total += student["mark"]
    Average = Total / len(students)        
    print(f"Class average: {Average}")

while True:
    print("=" *40)
    print("Student Management System")
    print("=" *40)

    option = input (
        "Choose an option:\n"
        "1 = Add student: \n"
        "2 = Search student: \n"
        "3 = Update Student: \n"
        "4 = Delete student: \n"
        "5 = View all students: \n"
        "6 = Class average: \n"
        "7 = Exit: \n"

    )

    if option == "1":
        name = input("Enter student name: ")
        mark = int(input("Enter student mark: "))
        add_student(name, mark),
    elif option == "2":
        name = input("Enter student name: ")
        search_student(name)
    elif option == "3":
        name = input("Enter student name: ")
        new_mark = int(input("Enter new mark: "))  
        mark_update(name, new_mark)
    elif option == "4":
        name = input("Enter student name: ")
        delete_student(name)
    elif option == "5":
        view_all_students()
    elif option == "6":
        class_average()
    elif option == "7":
        print("Goodbye!")
        break
    else:
        print("Invalid entry!")            

