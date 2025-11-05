# from flask import Flask, render_template, request
# import math

# app = Flask(__name__)

def circle_area(radius):
    if radius > 0:
        area = math.pi * radius ** 2
    else:
        print("the radius must be positive number")
    return area

def rect_area(length,width):
    if length == width:
        area =length* length
    else:   
        area =length * width
    return area

def triangle_area(base ,height):
    area = base * height   
    return area 


def square_area(side):
    return side * side

def perimeter_circle(radius):
    perimeter = 2* math.pi *radius  
    return perimeter       

def perimeter_rect(length ,width):
    if length == width :
        perimeter = 4 * length
    else:
        perimeter = (2* length ) + (2* width)  
    return perimeter 

def perimeter_triangle(a,b,c):
    perimeter = a + b + c
    return perimeter


# def main():
#     try:
#         print("area perimeter calculator")
#         print("choose what you want to calculate ")
#         print("area")
#         print("perimeter")
#         choice1 = input("enter your choice ").lower()
#         print("circle")
#         print("rectangle")
#         print("square")
#         print("traingle")
#         choice2 = input("enter which shape you want to calculate").lower()
#         if choice1 == "area":
#             if choice2 == "circle":
#                 radius = float(input("enter the radius"))
#                 print("area of circle",circle_area(radius))
            
#             elif choice2 == "rectangle":
#                 length = float(input("enter the length"))
#                 width = float(input("enter the width"))
#                 print(f"area",rect_area(length,width))
                
#             elif choice2 == "triangle":
#                 base = float(input("enter the base"))
#                 height = float(input("enter the height"))
#                 print("area of triangle",triangle_area(base,height))
            
#             else:
#                 print("invalid shape..shape not in the list")
        
#         elif choice1 == "perimeter":
#             if choice2 == "circle":
#                 radius = float(input("enter the radius"))
#                 print("perimeter of circle",perimeter_circle(radius))
            
#             elif choice2 == "rectangle":
#                 length = float(input("enter the length"))
#                 width = float(input("enter the width"))
#                 print(f"perimeter",perimeter_rect(length,width))
                
#             elif choice2 == "triangle":
#                 base = float(input("enter the base"))
#                 height = float(input("enter the height"))
#                 print("perimeter of triangle",perimeter_triangle(base,height))
            
#             else:
#                 print("invalid choice..choice not in the list")
#     except ValueError:
#         print("enter the valid value..the measures must be positive")
#     except TypeError:
#         print("enter valid type... the measures must be numbers")
#     except ZeroDivisionError:
#         print("divisible by zero is not possible")
#     except Exception:
#         print("something went wrong!")
        
    
# if __name__ == "__main__" :
#     app.run(debug=True)
                
                
            
from flask import Flask, render_template, request
import math

app = Flask(__name__)

def circle_area(radius):
    if radius > 0:
        area = math.pi * radius ** 2
    else:
        print("the radius must be positive number")
    return area

def rect_area(length,width):
    if length == width:
        area =length* length
    else:   
        area =length * width
    return area

def triangle_area(base ,height):
    area = base * height   
    return area 


def square_area(side):
    return side * side

def perimeter_circle(radius):
    perimeter = 2* math.pi *radius  
    return perimeter       

def perimeter_rect(length ,width):
    if length == width :
        perimeter = 4 * length
    else:
        perimeter = (2* length ) + (2* width)  
    return perimeter 

def perimeter_triangle(a,b,c):
    perimeter = a + b + c
    return perimeter


# ---- Routes ----
@app.route('/')
def index():
    return render_template('index.html',result=None)

@app.route('/calculate', methods=['POST'])
def calculate():
    calc_type = request.form['calc_type']
    shape = request.form['shape']
    
    result = None

    try:
        if calc_type == "area":
            if shape == "circle":
                radius = float(request.form['radius'])
                result = f"Area of Circle: {circle_area(radius):.2f}"
            elif shape == "rectangle":
                length = float(request.form['length'])
                width = float(request.form['width'])
                result = f"Area of Rectangle: {rect_area(length, width):.2f}"
            elif shape == "triangle":
                base = float(request.form['base'])
                height = float(request.form['height'])
                result = f"Area of Triangle: {triangle_area(base, height):.2f}"
        
        elif calc_type == "perimeter":
            if shape == "circle":
                radius = float(request.form['radius'])
                result = f"Perimeter of Circle: {perimeter_circle(radius):.2f}"
            elif shape == "rectangle":
                length = float(request.form['length'])
                width = float(request.form['width'])
                result = f"Perimeter of Rectangle: {perimeter_rect(length, width):.2f}"
            elif shape == "square":
                side = float(request.form['side'])
                result = f"Perimeter of Square: {perimeter_rect(side, side):.2f}"
            elif shape == "triangle":
                a = float(request.form['a'])
                b = float(request.form['b'])
                c = float(request.form['c'])
                result = f"Perimeter of Triangle: {perimeter_triangle(a, b, c):.2f}"
        
    except ValueError:
        result = "Please enter valid numeric values."

    return render_template('index.html', result=result)

if __name__ == "__main__":
    app.run(debug=True)
    