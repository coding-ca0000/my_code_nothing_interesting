import math
# the cirdumference of cirlce
pi = math.pi
r = int(input("r>"))
c = 2 * pi * r
print("the cirtcumference is", round(c, 2)) 
# the area of circle
a = pi * r * r
print("the area is", round(a, 2))
#hypotenuse of a regtancle
ca = int(input("side a>"))
cb = int(input("side b>"))
cc = math.sqrt(pow(ca, 2) + pow(cb, 2))
print("the hypotenuse is", round(cc, 2))