import turtle
import time

# screen setup
screen = turtle.Screen()
screen.setup(width=600, height=700)
screen.bgcolor("#1a1a1a") 
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()

def draw_lamp(is_on):
    t.clear()
    
    # lamp head
    shade_color = "#ffeb3b" if is_on else "#555555"
    t.penup()
    t.goto(-100, 50)
    t.begin_fill()
    t.color(shade_color)
    t.goto(100, 50)
    t.goto(70, 200)
    t.goto(-70, 200)
    t.goto(-100, 50)
    t.end_fill()
    
    # lamp stand
    t.penup()
    t.goto(-10, 50)
    t.begin_fill()
    t.color("#a1a1a1")
    t.goto(10, 50)
    t.goto(10, -150)
    t.goto(-10, -150)
    t.goto(-10, 50)
    t.end_fill()
    
    # base
    t.penup()
    t.goto(-60, -150)
    t.begin_fill()
    t.goto(60, -150)
    t.goto(70, -180)
    t.goto(-70, -180)
    t.goto(-60, -150)
    t.end_fill()

    if is_on:
        screen.bgcolor("#2c2c2c")
        t.penup()
        t.goto(0, 20)
        t.color("#4490e7")
        t.write("LIGHT IS ON", align="center", font=("Arial", 16, "bold"))
        
        # light glow
        t.penup()
        t.goto(-100, 50)
        t.begin_fill()
        t.color("#62dce0")
        t.goto(100, 50)
        t.goto(200, -300)
        t.goto(-200, -300)
        t.goto(-100, 50)
        t.end_fill()
    else:
        t.penup()
        t.goto(0, 20)
        t.color("white")
        t.write("Waiting 3 seconds...", align="center", font=("Arial", 12, "normal"))

    screen.update()

# --- Main Logic ---
# Draw in OFF state first
draw_lamp(False)

# 3 seconds delay
time.sleep(3)

# Now turn it on
draw_lamp(True)

# This line is the most important, it will keep the window open
turtle.done()