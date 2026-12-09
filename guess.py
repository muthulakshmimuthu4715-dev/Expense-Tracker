import random
secret=random.randint(1,20)
attempts=0
while True:
    guess=int(input("guess a number from 1to20: "))
    attempts +=1
    if guess<secret:
        print("too low")
    elif guess>secret:
        print("too high")
    else:
        print(f"correct in { attempts} attempts")
        break
    for n in range(1,16):
        if n%15==0:
            print("fizzbuzz")
        elif n%3==0:
            print("fizz")
        elif n%5==0:
            print("buzz")
        else:
            print(n)

        
