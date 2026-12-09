numbers = [5,3,5,2,3,6,7,6]
result = []
for num in numbers:
    if num not in result:
        result.append(num)

print("original list:", numbers)
print("after removing duplicates:", result)




