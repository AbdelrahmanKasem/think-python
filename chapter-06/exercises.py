import sys
import math

def test(did_pass):
    """Print the result of a test"""

    linenum = sys._getframe(1).f_lineno

    if did_pass:
        print("Test at line {0} ok".format(linenum))
    else:
        print("Test at line {0} FAILED".format(linenum))
    

# Exercise No: 1
def turn_clockwise(ch):
    """Give the next direction in clockwise"""

    # "N", "E", "S", "W"

    if ch == 'N':
        return 'E'
    elif ch == 'E':
        return 'S'
    elif ch == 'S':
        return 'W'
    elif ch == 'W':
        return 'N'


# Exercise No: 2
def day_name(num):
    """Taking the name number and returning the name of the day"""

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


# Exercise No: 3
def day_num(name):
     """Taking the day name and returning the number of the day"""

     if name == "Sunday":
        return 0
     elif name == "Monday":
        return 1
     elif name == "Tuesday":
        return 2
     elif name == "Wednesday":
        return 3
     elif name == "Thursday":
        return 4
     elif name == "Friday":
        return 5
     elif name == "Saturday":
        return 6


# Exercise No: 4
def day_add(name, delta):
    """Taking the day name and the delta number, then return the name of the day"""

    number = day_num(name) + delta
    result_num = number % 7

    return day_name(result_num)


# Exercise No: 6
def days_in_month(name):
     """Taking the name of the month and returning the number of days in this month"""

     if name == "January":
          return 31
     elif name == "February":
        return 28
     elif name == "March":
             return 31
     elif name == "April":
             return 30
     elif name == "May":
             return 31
     elif name == "June":
             return 30
     elif name == "July":
             return 31
     elif name == "August":
             return 31
     elif name == "September":
             return 30
     elif name == "October":
             return 31
     elif name == "November":
             return 30
     elif name == "December":
             return 31

# Exercise No: 7
def to_secs(hours, minutes, seconds):
    """Taking hours, minutes and seconds and returning as seconds"""

    hours_in_seconds = hours * 60 * 60
    minutes_in_seconds = minutes * 60
    sum = hours_in_seconds + minutes_in_seconds + seconds
    
    return int(sum)

# Exercise No: 9
def hours_in(secs):
    """Taking the time in seconds and returning it and whole number of hours"""

    seconds_in_minutes = secs / 60
    minutes_in_hours = seconds_in_minutes / 60

    return int(minutes_in_hours)

def minutes_in(secs):
    "Taking the number of seconds and returning the number of the leftover minutes"

    seconds_in_minutes = secs / 60
    leftover_minutes = seconds_in_minutes - hours_in(secs) * 60

    return int(leftover_minutes)

def seconds_in(secs):
    """Taking the number of seconds and returning the leftover amount of seconds after turing them into hours and minutes"""
     
    leftover_seconds = secs - (hours_in(secs) * 60 * 60) - (minutes_in(secs) * 60)

    return leftover_seconds


# Exercise No: 11
def compare(a, b):
    """Taking two numbers a and b and returning 1 if a is greater than b, 0 if a equals b, -1 if a less than b"""

    if a > b:
        return 1
    elif a == b:
        return 0
    elif a < b:
        return -1

# Exercise No: 12
def hypotenuse(a, b):
    """Taking the length of two sides of a right triangle and returning the length of its hypotenuse"""

    hypo_length = math.sqrt(a ** 2 + b ** 2)

    return hypo_length


# Exercise No: 13
def slope(x1, y1, x2, y2):
    """Taking the coordinates of two points and returning the slope value of the line between them"""

    slop_value = (y2 - y1) / (x2 - x1)

    return slop_value


def intercept(x1, y1, x2, y2):
    """Taking the coordinates of two points and returning the y-intercept of them"""
     
    m = slope(x1, y1, x2, y2)

    return y1 - m * x1



# Exercise No: 14
def is_even(num):
    """Taking an integer number and returning True if it's even, and False if it's odd"""

    return num % 2 == 0

# Exercise No: 15
def is_odd(num):
    """Taking an integer number and returning True if it's odd, and False if it's even"""

    return not is_even(num)


# Exercise No: 16
def is_factor(f, n):
    """Taking two number f and n, then returning True if n is divisible by f, and False if it's not divisible by f"""

    return f != 0 and n % f == 0


# Exercise No: 17
def is_multiple(a, b):
    """taking two numbers a and b and returning True if b is a factor of a, and False if not"""

    return is_factor(b, a)

# Exercise No: 18
def f2c(t):
    """Taking the temperature in Fahrenheit and returning it in Celsius"""

    c = (t - 32) * (5 / 9)

    return round(c)

# Exercise No: 19
def c2f(t):
    """Taking the temperature in Celsius and returning it in Fahrenheit"""

    f = t * (9/5) + 32

    return round(f)

def test_suite():
    """Printing the result of the test suite"""

    test(turn_clockwise(42) == None)
    test(turn_clockwise("rubbish") == None)

    test(day_name(3) == "Wednesday")
    test(day_name(6) == "Saturday")
    test(day_name(42) == None)

    test(day_num("Friday") == 5)
    test(day_num("Sunday") == 0)
    test(day_num(day_name(3)) == 3)
    test(day_name(day_num("Thursday")) == "Thursday")
    test(day_num("Halloween") == None)

    test(day_add("Monday", 4) == "Friday")
    test(day_add("Tuesday", 0) == "Tuesday")
    test(day_add("Tuesday", 14) == "Tuesday")
    test(day_add("Sunday", 100) == "Tuesday")

    # It works because python handles negative modulo automatically
    test(day_add("Sunday", -1) == "Saturday")
    test(day_add("Sunday", -7) == "Sunday")
    test(day_add("Tuesday", -100) == "Sunday")

    test(days_in_month("February") == 28)
    test(days_in_month("December") == 31)

    test(to_secs(2, 30, 10) == 9010)
    test(to_secs(2, 0, 0) == 7200)
    test(to_secs(0, 2, 0) == 120)
    test(to_secs(0, 0, 42) == 42)
    test(to_secs(0, -10, 10) == -590)

    test(to_secs(2.5, 0, 10.71) == 9010)
    test(to_secs(2.433,0,0) == 8758)

    test(hours_in(9010) == 2)
    test(minutes_in(9010) == 30)
    test(seconds_in(9010) == 10)

    test(3 % 4 == 0) # It will fain because the result of the operation is 3 not 0
    test(3 % 4 == 3) # It will pass because it returns the correct value which is 3
    test(3 / 4 == 0) # It will fail because it will return a floating point number not 0
    test(3 // 4 == 0) # It will pass because the operation // will round it to 0
    test(3+4 * 2 == 14) # It will fail because the operation 4 * 2 will be done first based on PEMDAS (order of operations)
    test(4-2+2 == 0) # It will fail because it will return 4 not 0
    test(len("hello, world!") == 13) # It will pass because this string value doesn't equal 13

    test(compare(5, 4) == 1)
    test(compare(7, 7) == 0)
    test(compare(2, 3) == -1)
    test(compare(42, 1) == 1)

    test(hypotenuse(3, 4) == 5.0)
    test(hypotenuse(12, 5) == 13.0)
    test(hypotenuse(24, 7) == 25.0)
    test(hypotenuse(9, 12) == 15.0)

    test(slope(5, 3, 4, 2) == 1.0)
    test(slope(1, 2, 3, 2) == 0.0)
    test(slope(1, 2, 3, 3) == 0.5)
    test(slope(2, 4, 1, 2) == 2.0)
    test(intercept(1, 6, 3, 12) == 3.0)
    test(intercept(6, 1, 1, 6) == 7.0)
    test(intercept(4, 6, 12, 8) == 5.0)

    test(is_even(5) == False)
    test(is_even(-3) == False)
    test(is_even(-8) == True)

    test(is_odd(7) == True)
    test(is_odd(-7) == True)
    test(is_odd(0) == False)

    test(is_factor(3, 12))
    test(not is_factor(5, 12))
    test(is_factor(7, 14))
    test(not is_factor(7, 15))
    test(is_factor(1, 15))
    test(is_factor(15, 15))
    test(not is_factor(25, 15))

    test(is_multiple(12, 3))
    test(is_multiple(12, 4))
    test(not is_multiple(12, 5))
    test(is_multiple(12, 6))
    test(not is_multiple(12, 7))

    test(f2c(212) == 100)
    test(f2c(32) == 0)
    test(f2c(-40) == -40)
    test(f2c(36) == 2)
    test(f2c(37) == 3)
    test(f2c(38) == 3)
    test(f2c(39) == 4)

    test(c2f(0) == 32)
    test(c2f(100) == 212)
    test(c2f(-40) == -40)
    test(c2f(12) == 54)
    test(c2f(18) == 64)
    test(c2f(-48) == -54)


test_suite()
