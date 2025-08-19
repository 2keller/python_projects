
#select a random number from 1 to 100 
import random

magic_number = random.randint(1, 100)
#ask user to enter a number 


#check to see if the number is the same as the guessed number

while True:
    guess_count = 0
    guess = int(input("Please enter a number between 1 and 100: "))
    if guess == magic_number:
        print("congrats you have guessed the number correctly")
        exit()
    elif guess < magic_number:
        print("your guess is too low")
    elif guess > magic_number:
        print("your guess is too high")

    
    guess_count += 1

    if guess_count >= 5:
        print("Sorry, you've used all your guesses. The magic number was:", magic_number)
        exit()