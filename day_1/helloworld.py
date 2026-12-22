
def add_two_numbers(number1 = 4, number2 = 3):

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


def euclidean_distance(number1, number2):
    print(abs(float(number1) - float(number2)))



def main():
    add_two_numbers()
    random_prints()
    data_type_info()
    euclidean_distance(2, 3)
    euclidean_distance(10, 8)


if __name__ == "__main__":
    main()