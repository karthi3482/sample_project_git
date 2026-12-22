#Email Validation
emp_name = input("Enter your Name:")
pw = input("Enter your Password:")
if pw != "L059":
    print("Incorrect Password Entered")
    print(input("Enter your Password again:"))
else:
    print("Access Granted")
    print(f"Employee Name:{emp_name}")
