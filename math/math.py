from sympy import symbols

def Main():
    x, y = symbols('x y')
    expr = x + 2*y
    return expr

expression = Main()
print(f"Expression: {expression}")        