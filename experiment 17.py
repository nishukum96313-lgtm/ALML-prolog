age = int(input("Enter age: "))
citizen = input("Are you a citizen? (yes/no): ").lower()

if age >= 18 and citizen == "yes":
    print("Eligible")
else:
    print("Not Eligible")
