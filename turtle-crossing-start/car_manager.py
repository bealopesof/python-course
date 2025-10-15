from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10



class CarManager:
    def __init__(self):
        self.cars = []
        self.car_speed = STARTING_MOVE_DISTANCE

    def create_car(self):
        if random.randint(1, 6) == 1:
            new_car = Turtle("square")
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(random.choice(COLORS))
            new_car.penup()
            new_car.goto(300, random.randint(-240, 240))
            self.cars.append(new_car)

    def move_cars(self):
        for car in self.cars:
            car.backward(self.car_speed)
            #Remove carros que sairam da tela
            if car.xcor() < -320:
                car.hideturtle()
                self.cars.remove(car)


    def level_up(self):
        self.car_speed += MOVE_INCREMENT

    def hide_all_cars(self):
        for car in self.cars:
            car.hideturtle()
        self.cars.clear()
