def check_palindrome(word):
    word=word.lower()
    if word==word[::-1]:
        print("it is a palindrome")
    else:
        print("it is not a palindrome")
word=input("enter a word: ")
check_palindrome(word)
                