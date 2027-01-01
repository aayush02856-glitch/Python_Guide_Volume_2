#  Use from math import ... to compute the hypotenuse of a right triangle with sides 6 and 8
#  and the area of a circle of radius 5.

import math as m 

def hypotenuse(side1, side2) -> int :
    return m.sqrt(side1**2 + side2**2)

def area_circle(radius) -> float:
    return round(m.pi*(radius**2),2)

def main():
    print("Hypotenuse of a right triangle with sides 6 and 8 : ",hypotenuse(6, 8))
    print("The area of a circle of radius 5 : ",area_circle(5))

main()