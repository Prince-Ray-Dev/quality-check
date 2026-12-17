def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
    
add = add(10,5) 
divide = divide(100,6)
print(add)
print(divide)
