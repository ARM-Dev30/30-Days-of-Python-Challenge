
import math
import keyword
from countries import countries


# Write a function called is_prime, which checks if a number is prime.

def is_prime(number):

    if number <= 1:
        return False

    sqr_number = int(math.sqrt(number) + 1)
    for i in range(2, sqr_number):
        if number % i == 0:
            return False

    return True

    

# Write a functions which checks if all items are unique in the list.

def unique(multiple_values):

    unique_values = set(multiple_values)

    if len(unique_values) == len(multiple_values):
        return True
    else:
        return False




# Write a function which checks if all the items of the list are of the same data type.

def same_data_type(multiple_values):

    data_types = set()

    for data in multiple_values:
        data_types.add(type(data))

    if len(data_types) == 1:
        return True
    else:
        return False


# Write a function which check if provided variable is a valid python variable
def valid_python_variable(variable):
    return str(variable).isidentifier() and not keyword.iskeyword(str(variable))


# Create a function called the most_spoken_languages in the world. 
# It should return 10 or 20 most spoken languages in the world in descending order

def most_spoken_languages(top_n):
    
    sorted_countries_population = sorted(countries, key=lambda x: x.get("population"), reverse=True)
    population = dict()
    count = 0
    while True:
        
        for language in sorted_countries_population[count]["languages"]:
            if language not in population:
                population[language] = (sorted_countries_population[count]["population"] / 
                                        len(sorted_countries_population[count]["languages"]))
            else:
                population[language] = (sorted_countries_population[count]["population"] / 
                                        len(sorted_countries_population[count]["languages"])) + population[language]
        count += 1
            
        
        if len(population) >= top_n:
            break
        
    return sorted(population.items(), key=lambda item: item[1], reverse=True)

    
# Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.

def most_populated_countries(top_n):
    
    sorted_countries_population = sorted(countries, key=lambda x: x.get("population"), reverse=True)
    
    population = dict()
    count = 0
    while True:
                
        population[sorted_countries_population[count]["name"]] = sorted_countries_population[count]["population"]
        count += 1
            
        if len(population) >= top_n:
            break
        
    return sorted(population.items(), key=lambda item: item[1], reverse=True)

      
def main():
    #print(most_spoken_languages(5))
    print(most_populated_countries(5))


if __name__ == '__main__':
    main()
    

