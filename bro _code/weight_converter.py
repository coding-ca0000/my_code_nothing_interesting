weight = float(input("enter yout wieght>"))
unit = str(input("kilos or pounds (k / l)"))
if unit == "k":
    weight = weight * 2.205
    print(round(weight, 2))
elif unit == "l":
    weight = weight / 2.205
    print(round(weight, 2))
else:
    print("invalid unit")