'''/*The Collatz Sequence
Write a function named collatz() that has one parameter named number. If
number is even, then collatz() should print number // 2 and return this value.
If number is odd, then collatz() should print and return 3 * number + 1.
Then write a program that lets the user type in an integer and that keeps
calling collatz() on that number until the function returns the value 1.
(Amazingly enough, this sequence actually works for any integer sooner
or later, using this sequence, youll arrive at 1! Even mathematicians arent
sure why. Your program is exploring whats called the Collatz sequence, some-
times called the simplest impossible math problem.)
Remember to convert the return value from input() to an integer with
the int() function; otherwise, it will be a string value.
Hint: An integer number is even if number % 2 == 0, and its odd if
number % 2 == 1.
The output of this program could look something like this:
Enter number:
3
10
5
16
8
4
2
1
Input Validation
Add try and except statements to the previous practice put a announcement we're doing overthewire bandit challenge this saturday like oject to detect whether the
user types in a noninteger string. Normally, the int() function will raise a
ValueError error if it is passed a noninteger string, as in int('puppy'). In the
except clause, print a message to the user saying they must enter an integer.
'''

#Code:

def collatz(number):
    while (number != 1):
        if number % 2 == 0:
            return number // 2
        elif number % 2 != 0:
            return 3 * number + 1

try:
    n = int(input("Enter the Number: "))
    while n != 1:
        n = collatz(n)
        print(n)

except ValueError:
    print("Enter a Valid Integer!")
    