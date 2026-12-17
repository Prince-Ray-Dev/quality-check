def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
    
    
add = add(23,6)   
subtract = subtract(3,5)        
multiply = multiply(4,7)
divide = divide(8,3) 
print(add)
print(subtract)
print(multiply)
print(divide)
