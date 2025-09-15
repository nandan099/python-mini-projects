def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b): return a / b 

while True:
    print("\nOperations: + - * /  (type 'exit' to quit)")
    op = input("Choose: ")
    if op == "exit": break
    
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        if op == "+": print(add(a, b))
        elif op == "-": print(sub(a, b))
        elif op == "*": print(mul(a, b))
        elif op == "/": print(div(a, b))
        else: print("Invalid operation.")
    except ValueError:
        print("Invalid number.")