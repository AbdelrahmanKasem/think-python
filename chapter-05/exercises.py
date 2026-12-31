import math
import turtle


# Exercise No: 1
def day_name(num):
    """Take a day number from 0 to 6 and return the name of the day as a string."""
    if num == 0:
        return "Sunday"
    elif num == 1:
        return "Monday"
    elif num == 2:
        return "Tuesday"
    elif num == 3:
        return "Wednesday"
    elif num == 4:
        return "Thursday"
    elif num == 5:
        return "Friday"
    elif num == 6:
        return "Saturday"


# Exercise No: 2
def return_day(starting_day, length_of_stay):
    result = (starting_day + length_of_stay) % 7
    return day_name(result)


# Exercise No: 3
"""
Logical opposite
(a) a > b                   answer: a <= b
(b) a >= b                  answer: a < b
(c) a >= 18 and day == 3    answer: a < 18 or day != 3
(d) a >= 18 and day != 3    answer: a < 18 or day == 3
"""

# Exercise No: 4
"""
(a) 3 == 3                  answer: True
(b) 3 != 3                  answer: False
(c) 3 >= 4                  answer: False
(d) not (3 < 4)             answer: False
"""

# Exercise No: 5
"""
+---+---+---+---------------------+

| p | q | r | (not (p and q)) or r |
+---+---+---+---------------------+

| F | F | F |        True         |
| F | F | T |        True         |
| F | T | F |        True         |
| F | T | T |        True         |
| T | F | F |        True         |
| T | F | T |        True         |
| T | T | F |        False        |
| T | T | T |        True         |
+---+---+---+---------------------+
"""


# Exercise No: 6
def grade(mark):
    if mark >= 75:
        return "First"
    elif mark >= 70:
        return "Upper Second"
    elif mark >= 60:
        return "Second"
    elif mark >= 50:
        return "Third"
    elif mark >= 45:
        return "F1 Supp"
    elif mark >= 40:
        return "F2"
    else:
        return "F3"


# Exercise No: 7 & 8
def draw_bar(t, height):
    """Get turtle t to draw one bar of a given height."""
    if height >= 200:
        t.fillcolor("red")
    elif height >= 100:
        t.fillcolor("yellow")
    else:
        t.fillcolor("green")

    t.begin_fill()
    t.left(90)
    t.forward(height)
    t.write(" " + str(height))
    t.right(90)
    t.forward(40)
    t.right(90)
    t.forward(height)
    t.left(90)
    t.end_fill()
    t.penup()
    t.forward(10)
    t.pendown()


# Exercise No: 9
"""
In the turtle program, if the height is negative, the bar will be filled in green
because it is less than 100, and the bar will be drawn upside down (flipped below the baseline).
"""


# Exercise No: 10
def find_hypot(a, b):
    return (a ** 2 + b ** 2) ** 0.5


# Exercise No: 11 (Assumes c is the longest side)
def is_rightangled(a, b, c):
    return abs((a ** 2 + b ** 2) - (c ** 2)) < 0.000001


# Exercise No: 12 (Accepts sides in any order)
def is_rightangled2(a, b, c):
    max_side = max(a, b, c)
    sum_of_other_two = (a ** 2 + b ** 2 + c ** 2) - (max_side ** 2)
    return abs(sum_of_other_two - (max_side ** 2)) < 0.000001


# Exercise No: 13
"""
Output of sqrt(2.0) test:
1.4142135623730951 2.0000000000000004
False

Reason: Computers have finite memory and cannot store infinite binary decimals
exactly, causing tiny floating-point rounding errors.
"""


if __name__ == "__main__":
    # Testing Exercise 6
    marks = [83, 75, 74.9, 70, 69.9, 65, 60, 59.9, 55, 50, 49.9, 45, 44.9, 40, 39.9, 2, 0]
    for m in marks:
        print(m, "->", grade(m))

    # Testing Exercise 11 & 12
    print("Right-angled (3, 4, 5):", is_rightangled(3, 4, 5))
    print("Right-angled any order (5, 4, 3):", is_rightangled2(5, 4, 3))

    # Testing Exercise 13
    sqrt_two = math.sqrt(2.0)
    print(sqrt_two, sqrt_two * sqrt_two)
    print(sqrt_two * sqrt_two == 2.0)

    # Turtle setup & Testing Exercise 7 & 8
    wn = turtle.Screen()
    wn.bgcolor("lightgreen")

    tess = turtle.Turtle()
    tess.pensize(3)
    tess.color("blue", "red")

    heights = [48, 117, 200, 240, 160, 260, 220]
    for h in heights:
        draw_bar(tess, h)

    wn.mainloop()