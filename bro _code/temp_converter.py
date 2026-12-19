temp = float(input("enter the temp>"))
unit = str(input("enter the unit (c / f )>"))
if unit == "c":
    temp = round(9 * temp / 5 - 32, 2)
    print(temp)
elif temp ==  "f":
    temp = round((temp - 32) * 5 / 9, 2)
    print(temp)
else:
    print("invalid unit")

    
