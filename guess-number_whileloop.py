secret = 59
attempts = 0

while True:
    guess = int(input("Guess a number: "))
    attempts += 1

    if guess < secret:
        print("too low")
    elif guess > secret:
        print("too high")
    else:
        print(f"Got it in {attempts} attempts.")
        break