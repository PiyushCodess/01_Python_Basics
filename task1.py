def multiply(a, b):
    return a * b

def add_and_multiply(x, y, z):
    s = x + y
    return multiply(s, z)

def format_result(x, y, z):
    result = add_and_multiply(x, y, z)
    return f"({x} + {y}) * {z} = {result}"

if __name__ == "__main__":
    print(format_result(2, 3, 4))
