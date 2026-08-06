students = [
    {
        "name": "Hlolani",
        "maths": 65,
        "english": 85,
        "science": 82
    },
    {
      "name": "Thokz",
      "maths": 74,
      "english": 87, 
      "science": 30  
    },
    {
        "name": "Thuli",
        "maths": 49,
        "english": 42,
        "science": 35
    },
    {
        "name": "Sam",
        "maths": 58,
        "english": 70,
        "science": 98
    },
    {
        "name": "Zuks",
        "maths": 85,
        "english": 98,
        "science": 82
    }
]
results = []
for student in students:
    average = (
        student["maths"] +
        student["english"] +
        student["science"]
    ) / 3
    if average >= 80:
        grade = "A"
    elif average >= 70:
        grade = "B"
    elif average >= 60:
        grade = "C"
    elif average >= 50:
        grade = "D" 
    else:
        grade = "F"
    if average >= 50:
        status = "Pass"
    else:
        status = "Fail"    
result = {
    "name": student["name"],
    "average": average,
    "grade": grade,
    "status": status
     
}    
results.append(result)
