import random

def guess_checking(number, limit):
    number_of_guess = 0
    while True:
        number_of_guess +=1
        guess = input("make a guess")
        if not guess.isdigit():
            print("please enter a valid number")
            continue

        guess = int(guess)
        if guess == number :
            print("you guessed it right")
            break
        elif (guess < number) and (guess > 0) and (guess < limit): 
           print("your guess is too low")
        elif (guess > number) and (guess > 0) and (guess < limit): 
            print("your guess is too high")
        else: 
            print (f"make a guess between 0 and {limit}")

    return number_of_guess
    
def main():
    while True:
        limit = input("enter the number limit: " )
        if limit.isdigit():
            limit = int(limit)
            number = random.randint(1, int(limit))
            number_of_guess = guess_checking(number, limit)
            break
        else :
            print("please enter a valid number")

    print(f"you got the number in {number_of_guess} guesses")

main()