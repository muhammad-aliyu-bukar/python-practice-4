def gcd(a, b):
    # Base case: if b is 0, return a
    if b == 0:
        return a
    # Recursive case: gcd(b, a % b)
    return gcd(b, a % b)

print(gcd(48, 18))