def is_power(a, b):
    # Base case: a is 1 (b^0 = 1)
    if a == 1:
        return True
    # If a is not divisible by b, it's not a power of b
    if a % b != 0:
        return False
    # If a equals b (b^1 = b), it's a power of b
    if a == b:
        return True
    # Recursive case: check if a/b is a power of b
    return is_power(a // b, b)

print(is_power(8, 2))
print(is_power(12, 2))