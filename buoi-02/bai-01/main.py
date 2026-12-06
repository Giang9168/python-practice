from math import isqrt


def is_prime(n):
    if n < 2:
        return False
    return all(n % divisor for divisor in range(2, isqrt(n) + 1))


print("YES" if is_prime(int(input())) else "NO")
