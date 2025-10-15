from turtle import Turtle, Screen
import colorsys

timmy = Turtle() 
screen = Screen() 
screen.colormode(255)
timmy.pensize(3)

hue = 0 

# Function to generate rainbow colors in a gentle way
def rainbow_color():
    global hue 
    hue += 0.01 
    if hue > 1:
        hue = 0 
    r, g, b = colorsys.hsv_to_rgb(hue, 1, 1)
    return int(r * 255), int(g * 255), int(b * 255) 


screen.title("Etch a Sketch")

def move_forward():
    timmy.color(rainbow_color())
    timmy.forward(15)
    

def move_backward():
    timmy.color(rainbow_color())
    timmy.backward(15)

def turn_left():
    timmy.color(rainbow_color())
    timmy.left(15)

def turn_right():
    timmy.color(rainbow_color())
    timmy.right(15) 




def clear_and_home(): 
    timmy.clear()
    timmy.penup()
    timmy.home() 
    timmy.pendown()


screen.listen()
screen.onkey(key="w", fun=move_forward)
screen.onkey(key="s", fun=move_backward)
screen.onkey(key="a", fun=turn_left) 
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clear_and_home)


screen.onkey(key="Up", fun=move_forward)
screen.onkey(key="Down", fun=move_backward)
screen.onkey(key="Left", fun=turn_left) 
screen.onkey(key="Right", fun=turn_right)





screen.mainloop()