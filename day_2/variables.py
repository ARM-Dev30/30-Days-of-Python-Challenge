import math

# Day 2: 30 Days of python programming

first_name = 'Aaron'
last_name = 'Perez'
full_name = first_name + " " + last_name
country = 'Spain'
city = 'Sevilla'
age = 90
year = 2005
is_married = True
is_true = True
is_light_on = False

#Declare multiple variable on one line
people, number, hello = "marta", 5, 'hola'


print(type(first_name))
print(len(first_name))
print(len(last_name))

num_one = 5
num_two = 4
total = num_one + num_two



def radious_circle(radious):
    area_of_circle = math.pi * (radious ** 2)
    circum_of_circle = 2 * math.pi * radious

    print(f'Area of circle: {area_of_circle}')
    print(f'Circumference of circle: {circum_of_circle}')


radious_circle(int(input('Radious of Circle: ')))