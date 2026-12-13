secret_number = 35
attempts = 5
while True:
    person_guess = int(input("Guess the secret number between 1 and 50: "))
    attempts -= 1
    if person_guess == secret_number:
        print("Congratulations! You've guessed the secret number.")
        break
    else:
            if attempts == 0:
                print("Sorry, you've run out of attempts. The secret number was:", secret_number)
                break
            else:
                print(f"Incorrect guess. You have {attempts} attempts left. Try again.")
                for i in range(1, attempts + 1):
                     print( "❤️", end=" ")
                print()  # Move to the next line after printing hearts