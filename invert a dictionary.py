
my_dict = {
    "apple": 1,
    "banana": 2,
    "orange": 3,
    "mango": 4
}

inverted_dict = {}

for key, value in my_dict.items():
    inverted_dict[value] = key

print("Original Dictionary:", my_dict)
print("Inverted Dictionary:", inverted_dict)
