import math

def operaciones_basicas(number1 = 4, number2 = 3):

    print(number1 + number2)
    print(number1 - number2)
    print(number1 * number2)
    print(number1 % number2)
    print(number1 / number2)
    print(number1 ** number2)
    print(number1 // number2)


def random_prints():

    print('Aaron')
    print('I am enjoying 30 days of python')


def data_type_info():
    print(type(9.5))

# d = √((x2 − x1)² + (y2 − y1)²)
def euclidean_distance(x1, y1, x2, y2):

    print(math.sqrt((x2 -x1)**2 + (y2 - y1)**2))
    



def main():
    operaciones_basicas()
    random_prints()
    data_type_info()
    euclidean_distance(2, 3, 10, 8)


if __name__ == "__main__":
    main()