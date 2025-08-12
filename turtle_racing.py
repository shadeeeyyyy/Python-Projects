import turtle
import time
import random

WIDTH = 500
HEIGHT = 500
COLORS = ["green", "blue", "orange", "purple", "black", "red", "yellow", "brown", "cyan", "violet"]

def get_no_of_turtles():
    while True:
        racers = input("enter the number of turtles (2-10)")
        if racers.isdigit():
            racers = int(racers)
            if 2 <= racers <= 10:
                break
            else :
                print("enter number between 2 & 10")
        else:
            print("enter a valid number")
    return racers

def create_turtles(colors):
    turtles = []
    spacing_x = WIDTH // (len(colors) + 1)
    for i, color in enumerate(colors):
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.left(90)
        racer.penup()
        racer.setpos(-WIDTH//2 + (i+1) * spacing_x, -HEIGHT//2 + 20) 
        racer.pendown()
        turtles.append(racer)
    return turtles

def race(colors):
    turtles = create_turtles(colors)

    while True:
        for racer in turtles:
            distance = random.randrange(2, 20)
            racer.forward(distance)

            x, y = racer.pos()
            if y >= HEIGHT //2 - 10:
                return colors[turtles.index(racer)]
            
def start_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle Racing...")

racers = get_no_of_turtles()
start_turtle()
random.shuffle(COLORS)
colors = COLORS[:racers]
winner = race(colors)
print(f"winner: {winner} turtle")
time.sleep(3)