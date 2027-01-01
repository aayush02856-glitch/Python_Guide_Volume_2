# Create mathutils.py with is_even(), is_prime() and factorial(). 

def is_even(number):
    return "True" if number % 2 == 0 else "False"

def is_prime(number):
    count = 0
    for num in range(2,number + 1):
        if number % num == 0 :
            count += 1
    return "True" if count == 1 else "False"

def factorial(number):
    return number * factorial(number - 1) if number != 0 else 1