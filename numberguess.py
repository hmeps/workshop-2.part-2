import random
random_int = random.randint(1, 10)
guess_int = int(input("Guess the Random Integer from 1-10: "))
if guess_int == random_int:
    print("You got it Correct!")
elif guess_int > random_int:
    print("You guessed too High!")
elif guess_int < random_int:
    print("Your guess was too Low!")
elif guess_int > 10:
    print("You chose a number out of the range!")