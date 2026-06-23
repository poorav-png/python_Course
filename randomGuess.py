import random as rd

number=rd.randint(1,100)
attempt=0

print("===== Guessing Game =====")
print("Enter a number between 1 to 100")

while True :
    guess=int(input("Enter your guess : "))
    attempt+=1
if  guess < 1  or  guess < 100 :
    print("Enter a number between 1 to 100")
elif guess<number :
    print("Too low try guessing higher")
elif guess>number :
    print("Too high try guessing lower")
else :
    print(f"You have successfully guessed the number pm {attempt} ")