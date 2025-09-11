expression = input("Expression: ").strip()
x, operator, z = expression.split()
x = float(x)
z = float(z)

if operator == "+":
    result = x + z
elif operator == "-":
    result = x - z
elif operator == "*":
    result = x * z
elif operator == "/":
    result = x / z

print(f"{result:.1f}")
