# Day 3 Practice
import math

age = 30
height = 5.10
complex_number = 5j

def area_of_triangle():

    base = input("Enter Base: ")
    height = input("Enter Height: ")

    area =  0.5 * int(base) * int(height)

    print(f'The area of the triange is {area}')


def perimeter_of_triangle():

    sida_a = input("Enter side A: ")
    sida_b = input("Enter side B: ")
    sida_c = input("Enter side C: ")

    perimeter = int(sida_a) + int(sida_b) + int(sida_c)

    print(f'The perimeter of the triange is {perimeter}')


def length_rectangle():

    length = int(input("Length of rectangle: "))
    width = int(input("Width of rectangle: "))

    area = length * width
    perimeter = 2 * (length + width)

    print(f'The area of the rectangle is {area}')
    print(f'The perimeter of the rectangle is {perimeter}')


def radious_circle(radious):
    area_of_circle = math.pi * (radious ** 2)
    circum_of_circle = 2 * math.pi * radious

    print(f'Area of circle: {area_of_circle}')
    print(f'Circumference of circle: {circum_of_circle}')


def slope_xintercept_yintercept(x1, y1, x2, y2):

    m = (y2-y1)/(x2-x1)
    b = y1 - m * x1 
    x_int = -b / m
    euclidean_dis = math.sqrt(((x2 - x1)**2 + (y2 - y1)**2))

    print(f'Slope is: {m}')
    print(f'X Intercept is: {x_int}')
    print(f'Y Intercept is: {b}')
    print(f'Euclidean distance: {euclidean_dis}')

    return m


def value_of_y(x):
    return x**2 + 6*x + 9


def rate_per_hour():

    hours = int(input('Enter Hours: '))
    rate = float(input('Enter rate per hour: '))

    print(f'Your weekly earning is {hours * rate}')


def seconds_lived():

    year = int(input("Enter number of years you have lived: "))

    print(f"You have lived for {year * 31536000} seconds.")


def create_matriz():
    
    n = 1
    matriz = []

    while n <= 5:
        row = []
        row.append(n)
        for i in range(4):
            row.append(n ** i)
        matriz.append(row)
        n += 1

    for row in matriz:
        print(row)


def create_matriz_better():

    matrix = [[row] + [row ** n for n in range(4)] for row in range(1, 6)]

    for row in matrix:
        print(row)
    

def main():
    #create_matriz()
    create_matriz_better()


if __name__  == "__main__":
    main()