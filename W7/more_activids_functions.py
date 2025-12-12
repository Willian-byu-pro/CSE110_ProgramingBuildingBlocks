import math

#function para areas de quadrados

"""def compute_area_square(result):
    area_square = (result*result)
    return area_square


    
side_square = float(input(" Wich the side of a square? "))

area_square = compute_area_square(side_square)
print(area_square)

#function para areas de retangulos

def compute_area_rectangle(base, tall):
     area = base*tall
     return area

base = float(input("What's is the base of retangle? "))
tall = float(input("What's is the side of retangle? "))

area_retangle = compute_area_rectangle(base, tall)
print(area_retangle)
    

#function para areas de circulo

def compute_area_circle(radius_cir):
     area = math.pi*(radius_cir*radius_cir)
     return area
     

radius = float(input("What is the radius of the circle? "))
area_circle = compute_area_circle(radius)
print(f"{area_circle:.2f}") """
     

while True:
    print("What form your have:")
    print("1 - Square")
    print("2 - Retangle")
    print("3 - Circle")
    print("quit")
    option = str(input("Select a number for calculeter the area: ")).lower()

    if option == "1":
         
        def compute_area_square(result):
          area_square = (result*result)
          return area_square
   
        side_square = float(input(" Wich the side of a square? "))

        area_square = compute_area_square(side_square)
        print(area_square)





    if option == "2":
        def compute_area_rectangle(base, tall):
         area = base*tall
         return area

        base = float(input("What's is the base of retangle? "))
        tall = float(input("What's is the side of retangle? "))

        area_retangle = compute_area_rectangle(base, tall)
        print(area_retangle)


    if option == "3":

        def compute_area_circle(radius_cir):
         area = math.pi*(radius_cir*radius_cir)
         return area
     

        radius = float(input("What is the radius of the circle? "))
        area_circle = compute_area_circle(radius)
        print(f"{area_circle:.2f}")

    if option == "quit":
       print("Thanks")
    
       break




#Resultado mais simplificado = fornecido pelo professor do modulo



"""
Author: Brother Burton

Purpose: Use functions to calculate areas.
"""

import math

def compute_area_square(side):
    return side * side

def compute_area_rectangle(length, width):
    return length * width

def compute_area_circle(radius):
    return math.pi * radius * radius


# The main program starts here...
shape = ""

while shape != "quit":
    shape = input("What shape do you have? ")

    # Convert it to lower case once, so we don't have to keep converting it
    shape = shape.lower()

    if shape == "square":
        side = float(input("What is the length of the side? "))
        area = compute_area_square(side)
        print(f"The area is {area}")
    elif shape == "rectangle":
        length = float(input("What is the length? "))
        width = float(input("What is the width? "))
        area = compute_area_rectangle(length, width)
        print(f"The area is {area}")
    elif shape == "circle":
        radius = float(input("What is the radius? "))
        area = compute_area_circle(radius)
        print(f"The area is {area}")
    

    