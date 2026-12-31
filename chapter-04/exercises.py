import math
import turtle


# Exercise No: 1
def exercise1(t):
    for _ in range(5):
        for _ in range(4):
            t.forward(20)
            t.left(90)

        t.penup()
        t.forward(40)
        t.pendown()


# Exercise No: 2
def exercise2(t):
    count = 1
    diagonal_step = 10 * math.sqrt(2)  # ~14.14 units

    for _ in range(5):
        for _ in range(4):
            t.forward(20 * count)
            t.left(90)

        t.penup()
        t.right(135)
        t.forward(diagonal_step)
        t.left(135)
        t.pendown()

        count += 1


# Exercise No: 3
def draw_poly(t, n, sz):
    for _ in range(n):
        t.forward(sz)
        t.left(360 / n)


# Exercise No: 4
def exercise4(t):
    for _ in range(36):
        draw_poly(t, 4, 100)
        t.left(10)


# Exercise No: 5
def draw_spiral(t, angle):
    count = 1
    t.speed(0)
    for _ in range(85):
        for _ in range(2):
            t.right(angle)
            t.forward(count * 3)
        count += 1


# Exercise No: 6
def draw_equitriangle(t, sz):
    draw_poly(t, 3, sz)


# Exercise No: 7
def sum_to(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total


# Exercise No: 8
def area_of_circle(r):
    return math.pi * (r ** 2)


# Exercise No: 9
def draw_star(t):
    for _ in range(5):
        t.forward(100)
        t.right(144)


# Exercise No: 10
def five_stars(t):
    for _ in range(5):
        draw_star(t)
        t.penup()
        t.right(144)
        t.forward(150)
        t.pendown()


if __name__ == "__main__":
    # Turtle setup
    wn = turtle.Screen()
    wn.bgcolor("lightgreen")

    tess = turtle.Turtle()
    tess.pensize(3)
    tess.color("hotpink")

    # Example call (replace with whichever exercise you want to run)
    five_stars(tess)

    wn.mainloop()
