#RightTriangles.py

"""
This program takes three integers from the user and determineds if it can be a right triangle.
"""

print("Enter the side lengths of a triangle in integers and I will determine if it is a right triangle.")
a = int(input("Enter side1: "))
b = int(input("Enter side2: "))
c = int(input("Enter side3: "))
intermediate = 0

if a <= 0: #These if, elif, and else statements check to make sure that each number is greater than zero before running
    print("Error: Side1 must be positive!")
elif b <= 0:
    print("Error: Side2 must be positive!")
elif c <= 0:
    print("Error: Side3 must be positive!")
else:
    if a > b: #These statements makes c always be the biggest of the three numbers
        if a > c:
            intermediate = c
            c = a
            a = intermediate
    elif b > c:
        intermediate = c
        c = b
        b = intermediate
        
    if c >= (a + b): #This statement tells the user if they cannot be the sides of any triangle
        print("These could not be the sides of any triangle.")
    else:
        
        if c**2 == (a**2 + b**2): #These statements tell the user if they can be a right triangle or not and if not itll tell the user if it can be an acute triangle or an obtuse triangle
            print("These could be the sides of a right triangle!")
        else:
            print("These could not be the sides of a right triangle.")
            if c**2 < (a**2 + b**2):
                print("But they could be the sides of an acute triangle!")
            else:
                print("But they could be the sides of an obtuse triangle!")
        
