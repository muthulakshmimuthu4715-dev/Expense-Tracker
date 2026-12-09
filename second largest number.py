
numbers = [10, 25, 5, 40, 30]

largest = numbers[0]
second = None

for num in numbers[1:]:

    if num > largest:
        second = largest
        largest = num

    elif num != largest and (second is None or num > second):
        second = num

if second is None:
    print("Second largest number does not exist")
else:
    print("Second largest number:", second)
