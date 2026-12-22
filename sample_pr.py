#Email Validation
emp_name = input("Enter your Name:")
pw = input("Enter your Password:")
if pw != "L059":
    print("Incorrect Password Entered")
    print(input("Enter your Password again:"))
else:
    print("Access Granted")
    print(f"Employee Name:{emp_name}")

#ATM Withdrawal
balance = int(input("Enter your amount:"))
Amount = int(input("Enter your amount:"))

if balance % 100 !=0:
    print("Invalid amount entered")
elif Amount > balance:
    print("Insufficient balance")
else:
    print("Please Collect your cash")
    print("Balance:",balance-Amount)