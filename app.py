import random
guess_history = [ ]
number = int(input("Pick a number from 1-10 "))
guess = random.randint(1,10)
while number != guess:
    if number > guess: 
        print("your guess is greater than the number")
        print(f"The number was {guess}")
    else: 
        print("your guess is lower than the number")
        print(f"The number was {guess}")
    print("try again")
    guess_history.append(number)
    number = int(input("Pick a number "))
    guess = random.randint(1,10)

else: 
    print("winner!")
    for i in guess_history:
        print(f"your guess history was {i}")
        
        

