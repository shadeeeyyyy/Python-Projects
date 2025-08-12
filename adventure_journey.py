name =  input("Enter your name: ")
print(f"hi {name}, welcome to the game")
while True:
    play = input("Do you want to continue the game? (yes/no): ")
    if play == "yes":
        first_choice = input("You reached at the end of a straight road you can go eitther left or right. (left/right): ")
        if first_choice == "left":
            second_choice = input("you reach in a river, You can either swim across or go in a boat. (swim/boat):  ")
            if second_choice == "swim":
                print("While swimming you are eaten by alligator you lost")
            elif second_choice == "boat":
                print("Your boat had a hole and you drowned, you lost")
            else :
                print("Invalid choice")
        elif first_choice == "right":
            second_choice = input("You reach a broken Bridge, you can either take risk and pass through it or go back. (cross/back): ")
            if second_choice == "cross":
                third_choice = input("You crossed the bridge safetly and found a person near the bridge, do you want to talk to him? (yes/no): ")
                if third_choice == "yes":
                    print("The person handed the treasure to you, you won!")
                    break
                elif third_choice == "no":
                    print("You disowned the man, you lost")
                else:
                    print("Invalid choice")
            elif second_choice == "back":
                print("You went back and got lost in the forest, you lost")
            else : 
                print("Invalid choice")
        else:
                print("Invalid choice")
    else :
        print("Goodbye!")
        break