import turtle

# Exercise No: 1
def exercise1():
    for i in range(1000):
        print("We like Python’s turtles!")


# Exercise No: 2
"""
Attributes (state/properties):
- language
- wallpaper
- ip_address

Methods (behaviors/actions):
- play_video()
- call_person()
- take_picture()
"""


# Exercise No: 3
def exercise3():
    for i in ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]:
        print("One of the months of the year is", i)


# Exercise No: 4
"""
tess.left(3645) will make tess rotate 45 degrees, because 3645 % 360  equals 45
"""


# Exercise No: 5
def exercise5():
    xs = [12, 10, 32, 3, 66, 17, 42, 99, 20]
    total = 0
    product = 1

    # printing each number on a new line
    for i in xs:
        print(i)

    # printing each number and its square on a new line
    for i in xs:
        print(f"{i}\t{i ** 2}")

    for i in xs:
        total += i

    print(total)

    for i in xs:
        product *= i

    print(product)


# Exercise No: 6
def exercise6():
    # drawing triangle
    for i in range(3):
        tess.forward(50)
        tess.left(120)

    tess.penup()
    tess.forward(150)
    tess.pendown()

    # drawing square
    for i in range(4):
        tess.forward(50)
        tess.left(90)

    tess.penup()
    tess.forward(150)
    tess.pendown()

    # drawing hexagon
    for i in range(6):
        tess.forward(50)
        tess.left(60)

    tess.penup()
    tess.forward(150)
    tess.pendown()

    # drawing octagon
    for i in range(8):
        tess.forward(50)
        tess.left(45)


# Exercise No: 7
def exercise7():
    turns = [160, -43, 270, -97, -43, 200, -940, 17, -86]

    for i in turns:
        tess.left(i)
        tess.forward(100)

    print("Heading of tess is:", tess.heading())


# Exercise No: 8
# Printing the final heading of tess at the end of Exercise 7


# Exercise No: 9
"""
If we want to draw a regular polygon with 18 sides, we have to turn 20 degrees at each corner because 360 / 18 equals 20.
"""



# Exercise No: 10
"""
>>> import turtle           # importing the library "turtle"
>>> wn = turtle.Screen()    # creating a new screen
>>> tess = turtle.Turtle()  # creating a new instance of Turtle
>>> tess.right(90)          # turning tess 90 degrees to the right
>>> tess.left(3600)         # turning turtle 0 degrees
>>> tess.right(-90)         # turning turtle 90 degrees to the left
>>> tess.speed(10)          # making the speed of tess equal 10
>>> tess.left(3600)         # turning turtle 0 degrees
>>> tess.speed(0)           # setting tess to the fastest speed (no animation)
>>> tess.left(3645)         # turning tess 45 degrees to the left
>>> tess.forward(-100)      # moving tess 100 steps backward
"""


# Exercise No: 11
def exercise11():
    for i in range(5):
        tess.right(144)
        tess.forward(100)


# Exercise No: 12
def exercise12():
    wn.bgcolor("lightgreen")
    tess.color("blue")
    tess.shape("turtle")
    tess.stamp()
    tess.penup()

    for i in range(12):
        tess.left(30)
        tess.forward(60)
        tess.pendown()
        tess.forward(10)
        tess.penup()
        tess.forward(30)
        tess.stamp()
        tess.backward(100)


# Exercise No: 13
def exercise13():
    alex = turtle.Turtle()
    print(type(alex))       # Expected output: <class 'turtle.Turtle'>


# Exercise No: 14
"""
A group of turtles is called a bale 
"""


# Exercise No: 15
"""
- A group of pythons is called a nest, pit, den, or bed.
- No, a python is not a viper.
- No, a python is not venomous (it is a constrictor).
"""


if __name__ == "__main__":

    # turtle setup
    wn = turtle.Screen()
    tess = turtle.Turtle()
    tess.pensize(3)

    exercise13()
    
    wn.mainloop()