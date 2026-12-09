def get_min_max(items: list) -> tuple:
  """Return a (min, max) tuple from a non-empty list."""
  if not items:
    raise ValueError("Cannot find min and max of an empty list.")
  return (min(items), max(items))


# Example usage:
numbers = [14, 3, 27, -5, 42, 8]
print(get_min_max(numbers))

