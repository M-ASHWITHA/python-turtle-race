import turtle
import random
import time

WIDTH, HEIGHT=500, 550
COLORS=["red", "blue", "orange", "DeepPink3", "violet", "brown3", "green", "black", "yellow", "cyan3"]

def number_of_racers():
    while True:
        racers=input("Enter number of racers (2-10): ")
        if racers.isdigit():
            racers=int(racers)
            if 2<=racers<=10:
                print(f"{racers} selected.")
            else:
                print("Select in the range of 2-10")
                continue
        else:
            print("Please enter a valid number.")
            continue
        return racers

def display():
    screen=turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title("Turtle racing!")
    screen.bgcolor("plum3")

    return screen


def create_turtle(colors):
    turtles=[]
    spacing=WIDTH//(len(colors)+1)
    for i, color in enumerate(colors):
        racer=turtle.Turtle()
        racer.color(color)
        racer.shape('turtle')
        racer.penup()
        racer.left(90)
        racer.setpos(-WIDTH//2 + (i+1)*spacing, -HEIGHT//2 +10)
        racer.pendown()
        turtles.append(racer)

    return turtles

def race():
    turtles=create_turtle(colors)
    while True:
        for racer in turtles:
            dist=random.randrange(1, 20)
            racer.forward(dist)
        
            x,y=racer.pos()
            if y>=HEIGHT//2 - 10:
                print(f"{colors[turtles.index(racer)]} won!")
                return colors[turtles.index(racer)]


racers=number_of_racers()
display()
colors=random.shuffle(COLORS)
colors=COLORS[:racers]
race()
time.sleep(3)
#turtle.done()