from math import sqrt
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(sqrt(n)) + 1):
        if n % i == 0:
            return False
    return True
two_digit_primes = [n for n in range(10, 100) if is_prime(n)]
print(two_digit_primes)
# This will output the list of all two-digit prime numbers