import random as rd

secret = rd.randint(1, 20)

while True:
    guess = int(input("Enter a number between 1 and 20: "))

    if guess == secret:
        print("Congratulations! You guessed the secret number:", secret)
        break
    else:
        print("Your guess is wrong ,The secret number was ",secret)