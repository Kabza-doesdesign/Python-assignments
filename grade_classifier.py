learner_name = input("Learner name: ")
Maths = float(input("Maths mark: "))
English = float(input("English mark: "))
Physical_sciences = float(input("Physical science mark: "))
Total = Maths + English + Physical_sciences 
Average_mark = Total/3
if Average_mark >= 80:
    grade = "A"
elif Average_mark >= 70:
    grade = "B"  
elif Average_mark >= 60:
    grade = "C"
elif Average_mark >= 50:
    grade = "D"
else :
    grade = "F"
if Average_mark >= 50:
    status = "Pass"
else:
    status = "Fail"
flags = "None"    
if Maths < 40:
    flags =("Needs intervention")
if English < 40:
    flags =("Needs intervention")
if Physical_sciences < 40:
    flags =("Needs intervention")      

print("_________________________________________") 
print("___________REPORT CARD___________________")   
print("_________________________________________")
print(learner_name)
print("SUBJECTS")
print(f"{'Mathermatics':<30}{Maths}")
print(f"{'English':<30}{English}")
print(f"{'Physical sciences':<30}{Physical_sciences}")
print("=" * 40)
print(f"{'Average':<30}{Average_mark}")
print(f"{'Grade':<30}{grade}")
print(f"{'Status':<30}{status}")
print(f"{'Intervention':<30}{flags}")