import sys
import math
import turtle
import random

def test(did_pass):
    """A helper function to help us in unit testing, it tells us wether our code works well with the number of the line when we called the function"""
    
    linenum = sys._getframe(1).f_lineno

    if(did_pass):
        print("Test at line {0} OK".format(linenum))
    else:
        print("Test at line {0} FAILED".format(linenum))


# Exercise No: 1
def odd_count(ls):
    """Counting odd numbers"""

    count = 0
    for num in ls:
        if num % 2 != 0:
            count += 1

    return count


# Exercise No: 2
def sum_even(ls):
    """Summing even numbers"""

    total = 0
    for num in ls:
        if num % 2 == 0:
            total += num

    return total


# Exercise No: 3
def sum_negative(ls):
    """Summing negative numbers"""

    total = 0
    for num in ls:
        if num < 0:
            total += num

    return total


# Exercise No: 4
def count_len5(ls):
    """Counting words with length 5"""

    count = 0
    for word in ls:
        if len(word) == 5:
            count += 1

    return count


# Exercise No: 5
def sum_to_first_even(ls):
    """Sum elements in a list up to, but not including, the first even number."""
    
    total = 0
    
    for num in ls:
        if num % 2 == 0:
            break
        total += num
    
    return total


# Exercise No: 6
def occur_to_first_sam(ls):
    """Count how many words occur in a list up to and including the first occurrence of the word 'sam'"""

    count = 0
    for word in ls:
        if word == "sam":
            count += 1
            break

        count += 1

    return count


# Exercise No: 7
def sqrt(n):
    approx = n/2.0

    while True:
        better = (approx + n/approx)/2.0
        if abs(approx - better) < 0.001:
            return better
        
        approx = better
        
        print(better)


# Exercise No: 8
def print_multiples(n, high):
    """Print the first `high` multiples of `n` on a single line."""
    for i in range(1, high + 1):
        print(n * i, end="   ")
    print()


def print_mult_table(high):
    """Print a multiplication table from 1 to `high`."""
    for i in range(1, high + 1):
        print_multiples(i, high)


"""
EXECUTION TRACE FOR: print_mult_table(3)

1. print_mult_table(3) starts its outer loop (controls the rows):
   - Iteration 1: outer `i` = 1 -> calls print_multiples(n=1, high=3)
       * Inner loop (controls columns):
         - inner `i` = 1 -> prints "1   "
         - inner `i` = 2 -> prints "2   "
         - inner `i` = 3 -> prints "3   "
       * Inner loop ends -> print() outputs a newline.

   - Iteration 2: outer `i` = 2 -> calls print_multiples(n=2, high=3)
       * Inner loop:
         - inner `i` = 1 -> prints "2   "
         - inner `i` = 2 -> prints "4   "
         - inner `i` = 3 -> prints "6   "
       * Inner loop ends -> print() outputs a newline.

   - Iteration 3: outer `i` = 3 -> calls print_multiples(n=3, high=3)
       * Inner loop:
         - inner `i` = 1 -> prints "3   "
         - inner `i` = 2 -> prints "6   "
         - inner `i` = 3 -> prints "9   "
       * Inner loop ends -> print() outputs a newline.

2. Outer loop ends -> function finishes.

HOW IT WORKS:
- `print_mult_table` iterates down the rows (1 through `high`), passing each row
  number `i` as `n` into `print_multiples`.
- `print_multiples` iterates across the columns (1 through `high`), multiplying `n * i`
  and using `end="   "` to stay on the same line before `print()` starts the next row.
- Even though both functions use `i` as a loop variable, they do not overwrite each
  other because each function has its own local scope.
"""


# Exercise No: 9
def print_triangular_number(n):
    """Printing triangular numbers from 1 to n"""

    for i in range (1, n + 1):
        print(f"{i}\t{i * (i + 1) // 2}")


# Exercise No: 10
def is_prime(n):
    """Check whether n is a prime number. Return True if prime, False otherwise."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, math.isqrt(n) + 1, 2):    # Skip division on even numbers
        if n % i == 0:
            return False

    return True


# Exercise No: 11
def drunk_pirate():
    turns = [(160, 20), (-43, 10), (270, 8), (-43, 12)]

    for angle, steps in turns:
        tess.left(angle)
        tess.forward(steps)


# Exercise No: 12
def draw_house():
    """Draw a house with an X inside in one stroke without retracing edges."""
    
    side = 100
    diag = side * math.sqrt(2)

    turns = [
        (90, side),
        (-30, side),
        (-120, side),
        (-120, side),
        (135, diag),
        (-135, side),
        (-135, diag),
        (-135, side),
    ]

    for angle, steps in turns:
        tess.left(angle)
        tess.forward(steps)


# Exercise No: 13
"""
- only Shapes 1, 2, 3, and 6 can be drawn in a single continuous stroke
"""


# Exercise No: 14
def num_digits(n):
    """Return the number of decimal digits in any integer n."""
    
    if n == 0:
        return 1

    n = abs(n)
    count = 0
    while n != 0:
        count += 1
        n //= 10

    return count


# Exercise No: 15
def num_even_digits(n):
    """Return the number of even decimal digits in any integer n."""

    if n == 0:
        return 1

    n = abs(n)
    count = 0
    while n != 0:
        digit = n % 10
        if digit % 2 == 0:
            count += 1
        n //= 10

    return count


# Exercise No: 16
def sum_of_squares(xs):
    """Return the sum of squares of the given numbers"""

    total = 0
    
    for num in xs:
        total += num ** 2

    return total


# Exercise No: 17
def play_once(human_plays_first):
    """
    Must play one round of the game. If the parameter
    is True, the human gets to play first, else the
    computer gets to play first. When the round ends,
    the return value of the function is one of
    -1 (human wins), 0 (game drawn),
    1 (computer wins).
    """
    rng = random.Random()
    result = rng.randrange(-1, 2)
    print("Human plays first={0}, winner={1} ".format(human_plays_first, result))
    return result


def game():
    """Manage multiple rounds, alternate turns, and track scores and win rates."""
    human_wins = 0
    computer_wins = 0
    draws = 0
    human_first = True

    while True:
        result = play_once(human_first)
        human_first = not human_first  # Part (c): Alternate who goes first

        # Part (a) & (b): Announce outcome and update scores
        if result == -1:
            print("You win!")
            human_wins += 1
        elif result == 0:
            print("Game drawn!")
            draws += 1
        else:
            print("I win!")
            computer_wins += 1

        # Part (b) & (d): Announce scores and human win percentage
        total_games = human_wins + computer_wins + draws
        win_percentage = (human_wins / total_games) * 100

        print(f"Score -> You: {human_wins} | Computer: {computer_wins} | Draws: {draws}")
        print(f"Your win percentage: {win_percentage:.1f}%\n")

        # Part (a): Ask to play again
        play_again = input("Do you want to play again? (y/n): ").strip().lower()
        if play_again not in ("y", "yes"):
            print("Goodbye")
            break

        
def test_suite():

    test(odd_count([1, 2, 3, 4, 5]) == 3)

    test(sum_even([1, 2, 3, 4, 5]) == 6)

    test(sum_negative([1, -5, -2, 0, 4, 3, -9]) == -16)

    test(count_len5(["hello", "hi", "world", "New", "York"]) == 2)

    test(sum_to_first_even([1, 3, 4, 5]) == 4)
    test(sum_to_first_even([2, 3, 5]) == 0)
    test(sum_to_first_even([1, 3, 7, 5]) == 16)
    test(sum_to_first_even([]) == 0)    

    test(occur_to_first_sam(["cat", "dog", "sam", "bird"]) == 3)
    test(occur_to_first_sam(["sam", "cat", "dog"]) == 1)
    test(occur_to_first_sam(["cat", "dog"]) == 2)
    test(occur_to_first_sam([]) == 0)   

    test(is_prime(11))
    test(not is_prime(35))
    test(is_prime(19911121))
    test(not is_prime(-5))
    test(not is_prime(0))
    test(not is_prime(1))
    test(is_prime(2))
    test(not is_prime(4))
    test(not is_prime(9))

    test(num_digits(0) == 1)
    test(num_digits(-12345) == 5)

    test(num_even_digits(123456) == 3)
    test(num_even_digits(2468) == 4)
    test(num_even_digits(1357) == 0)
    test(num_even_digits(0) == 1)

    test(sum_of_squares([2, 3, 4]) == 29)
    test(sum_of_squares([ ]) == 0)
    test(sum_of_squares([2, -3, 4]) == 29)

if __name__ == "__main__":
    
    wn = turtle.Screen()
    tess = turtle.Turtle()
    
    print_mult_table(3)
    sqrt(25)
    print_triangular_number(5)
    test_suite()

    draw_house()

    game()


    wn.mainloop()