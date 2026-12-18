def add(a, b):
    return a +b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Division by zero"
    else:
        return a / b

def power(a, b):
    return a ** b

num_1 = int(input("Enter a number: "))
num_2 = int(input("Enter a number: "))

print("Addition : ", add(num_1, num_2))
print("Subtraction : ", sub(num_1, num_2))
print("Multiplication : ", mul(num_1, num_2))
print("Division : ", div(num_1, num_2))
print("Power:", power(num_1, num_2))
