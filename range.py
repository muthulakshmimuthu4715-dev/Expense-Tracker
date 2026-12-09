import math


def is_prime(n: int) -> bool:
  """Return True if n is a prime number, else False."""
  if n < 2:
    return False
  for i in range(2, math.isqrt(n) + 1):
    if n % i == 0:
      return False
  return True


def primes_in_range(start: int, end: int) -> list[int]:
  """Return a list of all prime numbers between start and end (inclusive)."""
  return [num for num in range(start, end + 1) if is_prime(num)]


# Example usage:
print(primes_in_range(10, 50))
