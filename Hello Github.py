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

def calculate(a, operator, b):
    ops = {
        '+': add,
        '-': subtract,
        '*': multiply,
        '/': divide,
    }
    if operator not in ops:
        raise ValueError(f"Unknown operator: '{operator}'. Use +, -, *, /")
    return ops[operator](a, b)


# --- Quick demo ---
if __name__ == "__main__":
    tests = [
        (10, '+', 5),
        (10, '-', 3),
        (4,  '*', 7),
        (20, '/', 4),
    ]
    #this is a test
    