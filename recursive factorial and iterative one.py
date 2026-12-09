def factorial_recursive(n: int) -> int:
  """Calculate n! using recursion."""
  if n < 0:
    raise ValueError("Factorial is not defined for negative numbers.")
  if n <= 1:
    return 1
  return n * factorial_recursive(n - 1)


def factorial_iterative(n: int) -> int:
  """Calculate n! using an iterative loop."""
  if n < 0:
    raise ValueError("Factorial is not defined for negative numbers.")
  result = 1
  for i in range(2, n + 1):
    result *= i
  return result



print(factorial_recursive(5))  
print(factorial_iterative(5))  

