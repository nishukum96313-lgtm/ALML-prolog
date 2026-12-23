battery = input("Battery working? yes/no: ").lower()
fuel = input("Fuel available? yes/no: ").lower()
engine = input("Engine starting? yes/no: ").lower()

if battery == "no":
    print("Battery Fault")
elif fuel == "no":
    print("Fuel Problem")
elif engine == "no":
    print("Engine Fault")
else:
    print("No Fault Detected")
