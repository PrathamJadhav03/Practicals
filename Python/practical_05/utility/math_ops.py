import math


def add(a, b):
    """Return the sum of a and b."""
    return a + b


def subtract(a, b):
    """Return the difference of a and b."""
    return a - b


def multiply(a, b):
    """Return the product of a and b."""
    return a * b


def divide(a, b):
    """Return the quotient of a and b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def power(a, b):
    """Return a raised to the power of b using math.pow."""
    return math.pow(a, b)


def modulus(a, b):
    """Return the modulus of a and b. Raises ValueError if b is zero."""
    if b == 0:
        raise ValueError("Cannot compute modulus with divisor zero.")
    return a % b


def square_root(n):
    """Return the square root of n using math.sqrt. Raises ValueError if n is negative."""
    if n < 0:
        raise ValueError("Square root is not defined for negative numbers.")
    return math.sqrt(n)


def factorial(n):
    """Return the factorial of n using math.factorial. Raises ValueError if n is negative."""
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    return math.factorial(n)


def is_prime(n):
    """Return True if n is a prime number, else False."""
    if n <= 1:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
