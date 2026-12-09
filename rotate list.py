
numbers = [10, 20, 30, 40, 50]
k = 2

n = len(numbers)

k = k % n

result = numbers[n-k:] + numbers[:n-k]

print("Original List:", numbers)
print("Rotated List:", result)
