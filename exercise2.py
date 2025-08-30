def is_divisible(x, y):
    if y == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return x % y == 0

# Test the function
print(is_divisible(9, 3))
#i use the modulus operator % to fine remainder of x/y