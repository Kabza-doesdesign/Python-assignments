Account_balance = 1000
Withdrawal = int(input("Withdrawal amount: "))
if Withdrawal <= 0:
    print("Invalid amount, withdraw more than R0!")
elif Withdrawal <= Account_balance:
    Remaining_balance = Account_balance-Withdrawal
    print(f"Withdrawal Successful! Balance remaining: R{Remaining_balance}")  
else:
    print('Declined. Insufficient funds!')