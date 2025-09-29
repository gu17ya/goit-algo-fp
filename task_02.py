import turtle
import math

def pifagor_tree(t, order, size):
    if order == 0:
        return

    # основна гілка
    t.forward(size)

    # збереження позиції і напряму
    position = t.position()
    heading = t.heading()
    new_size = size / math.sqrt(2)

    # ліва гілка
    t.left(45)
    pifagor_tree(t, order - 1, new_size)

    # повернення
    t.setposition(position)
    t.setheading(heading)

    # права гілка
    t.right(45)
    pifagor_tree(t, order - 1, new_size)

    # повернення і відхід назад
    t.setposition(position)
    t.setheading(heading)
    t.backward(size)

def draw(order, size=100):
    window = turtle.Screen()
    window.bgcolor("white")

    t = turtle.Turtle()
    t.hideturtle()
    t.speed(0)

    # ставимо "стовбур" знизу екрана
    t.penup()
    t.goto(0, -250)
    t.pendown()
    t.left(90)

    pifagor_tree(t, order, size)
    turtle.done()

if __name__ == "__main__":
    level = int(input("Введіть рівень рекурсії: "))
    draw(level, size=120)
