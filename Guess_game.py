x = 7
i = 1

while i <= 3:
    r = int(input("Guess the number: "))

    if r == x:
        print("You guessed it right!")
        break
    else:
        print("You guessed it wrong!")
    
    i = i + 1

print(f"The number was: {x}")
