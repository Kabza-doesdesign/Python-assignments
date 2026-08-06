num1 = float(input("enter first number: "))
num2 = float(input("enter second number: "))
addition = num1+num2 
subtraction = num1-num2
multiplication = num1 * num2
if num2 ==0:
    division = "Cannot divide by zero!"
    floor_div = "cannot divide by zero!"
    modulus = "cannot divide by zero!"
else:
    division = num1/num2
    floor_div = num1//num2
    modulus = num1%num2
    print(division)
    print(modulus)
    print(floor_div)
print("_____________________________________")
print(f"{'Operation':<20}{'Results'}")
print("_____________________________________")
print(f"{'Addition':<20}{addition}")
print(f"{'Subtraction':<20}{subtraction}")
print(f"{'Multiplication':<20}{multiplication}")
print(f"{'Division':<20}{division}")
print(f"{'Modulus':<20}{modulus}")
print(f"{'Floor division':<20}{floor_div}")