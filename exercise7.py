def is_prime(n, divisor=2):
    # Handle edge cases
    if n < 2:
        return False
    # Base case: if / exceeds the square root of n, n is prime
    if divisor * divisor > n:
        return True
    # If n is divisible by /, it's not prime
    if n % divisor == 0:
        return False
    # Recursive case: check with the next divisor
    return is_prime(n, divisor + 1)

print(is_prime(7))
print(is_prime(9))