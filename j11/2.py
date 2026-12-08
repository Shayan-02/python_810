correct_number = 50

for i in range(3):
    guess = int(input("enter your guess: "))
    if guess == correct_number:
        print("you win")
        break
    else:
        if guess < correct_number:
            print("enter higher number")
        else:
            print("enter lower number")
else:
    print("Game over")