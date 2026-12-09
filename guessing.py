import random
while True:
    secret=random.randint(1,10)
    for i in range(5):
        guess=int(input("guess the number:"))
        if guess==secret:
            print("correct!")
            break
        else:
            print("Try again!")
    else:
        print("the number was", secret)
    play = input("play again? (yes/no): ")
    if play != "yes":
        break            

            