# Exercise No: 1
def exercise1():
    w1 = "All"
    w2 = "work"
    w3 = "and"
    w4 = "no"
    w5 = "play"
    w6 = "makes"
    w7 = "Jack"
    w8 = "a"
    w9 = "dull"
    w10 = "boy."

    print(w1, w2, w3, w4, w5, w6, w7, w8, w9, w10)


# Exercise No: 2
# (1 - 2) will be firstly evaluated, then it will be multiplied by 6 so the result will be -6 
def exercise2():
    print(6 * 1 - 2)     # Old value
    print(6 * (1 - 2))   # New value


# Exercise No: 3
# Adding a comment makes Python ignore the line


# Exercise No: 4
"""
>>> bruce = 6
>>> bruce + 4
10
"""


# Exercise No: 5
def exercise5():
    P = 10000
    n = 12
    r = .08
    t = float(input("Enter the number of years: "))

    print(round(P * (1 + r / n) ** (n * t), 2))


# Exercise No: 6
"""
>>> 5 % 2
1
>>> 9 % 5
4
>>> 15 % 12
3
>>> 12 % 15
12
>>> 6 % 6
0
>>> 0 % 7
0
>>> 7 % 0
Traceback (most recent call last):
  File "<python-input-6>", line 1, in <module>
    7 % 0
    ~~^~~
ZeroDivisionError: integer modulo by zero
"""


# Exercise No: 7
# The result of this question will be (2 + 51) % 24
def exercise7():
    print((2 + 51) % 24)

"""
Notes:
- Hours go in a cycle of 24, so we can use modulo to figure out the result
"""


# Exercise No: 8
def exercise8():
    current_hour = int(input("What is the current hour: "))
    time_to_wait = int(input("How many hours do you have to wait: "))

    print("The time when the alarm goes off is:", (current_hour + time_to_wait) % 24)


if __name__ == "__main__":
    exercise1()
    exercise2()
    exercise5()
    exercise7()
    exercise8()