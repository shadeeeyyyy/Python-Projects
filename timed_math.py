import random
import time

def generate_problem():
    number1 = random.randint(1, 9)
    number2 = random.randint(1, 9)
    operator = random.choice(OPERATORS)
    question = f"{number1} {operator} {number2}  "
    answer = eval(question)
    return question, answer

NO_OF_QUESTION = 5
OPERATORS = ["+", "*", "-"]
score = 0

start = input("press 'enter' to start, press'n' to quit")
if start != "n":
    start_time = time.time()
    for i in range(NO_OF_QUESTION):
        question, answer = generate_problem()
        while True:
            user_answer = int(input(f"question {i+1}: {question}= "))
            if user_answer == answer:
                break
    end_time = time.time()       
    total_time = round(end_time-start_time, 2)
    print(f"total time: {total_time}")
else :
    quit()
