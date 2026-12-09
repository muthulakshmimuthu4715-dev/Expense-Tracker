
def count_vowels(sentence):
    vowels = "aeiou"
    count = 0

    sentence = sentence.lower()

    for char in sentence:
        if char in vowels:
            count += 1

    return count


sentence = input("Enter a sentence: ")

result = count_vowels(sentence)

print("Number of vowels:", result)
