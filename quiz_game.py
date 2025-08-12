def questions():
    score = 0
    ans1=input("question 1: what doa CPU stands for?").lower()
    if ans1=="central processing unit":
        print("correct")
        score+=1
    else:
        print("incorrect")
    
    ans1=input("question 1: what doa GPU stands for?").lower()
    if ans1=="graphical processing unit":
        print("correct")
        score+=1
    else:
        print("incorrect")
    
    ans1=input("question 1: what doa RAM stands for?").lower()
    if ans1=="random access memory":
        print("correct")
        score+=1
    else:
        print("incorrect")

    ans1=input("question 1: what doa ROM stands for?").lower()
    if ans1=="read only memory":
        print("correct")
        score+=1
    else:
        print("incorrect")

    ans1=input("question 1: what doa VGI stands for?").lower()
    if ans1=="video graphic interface":
        print("correct")
        score+=1
    else:
        print("incorrect")

    return score

def main():
    print("Welcome to the computer QUiz")
    play=input("Do you want to play? (y/n): ").lower()
    if play == "y":
        print("lets start the game")
        score = questions()
        print(f"your score: {score}/5")
    else: 
        print("Thank you")

main()


