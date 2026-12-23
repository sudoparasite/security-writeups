In general, you always want to avoid duplicating code, because if you ever decide to update the code - if, for example, you find a bug you need to fix _ you'll have to remeber to change the code everywhere you copied it. 

**The None Value**
In Python there is a value called None, which represents the absence of a value. None is th eonly value of the NoneType data type. (Other programming language might call this value null, nil, or undefined). Just like the Boolean True or False values, None must be typed with a capital N.

**Keyword Arguments and print()**
Keyword arguments are identified by the keyword put before them in the function call. Keyword arguments are often used for optional parameters. For example, the print() function has the optional parameters end and sep to sepcify what should be printed at the end of its arguments and between its arguments (separating them)

**Local and Global Scope**
Parameters and variables that are assigned in a called function are said to exist in that function's local scope. Variable that exists in a local scope is called a local variable, while a variable that exists in the global scope is called a global variable.

**Functions as "Black Boxes"**
Often all you need to know about a function are its inputs (the parameters) and output values; you don't always have to burden yourself with how th funtion's code actually works hence we call it as 'Black Box'
- Writing functions without global variables is encouraged.

**Exception Handling**
Getting an error, or exception. in your python program means the entire program will crash. We don't want this to happen in real-world programs. Instead we want the program to detect errors, handle them, and then continue to run.

**Guess the Number:**
```
import random
secretNumber = random.randint(1,20)
print('I am thinking of a number between 1 to 20')

for guessTaken in range(1, 7):
	print('Take a guess.')
	guess = int(input())

	if guess < secretNumber:
		print('Your guess is too low')
	elif guess > secretNumber:
		print('Your guess is too high')
	else:
		break

if guess == secretNumber:
	print('Correct!')
else:
	print('Wrong! I was thinking of ' + str(secretNumber))
```

**Practice Questions**
1. Why are functions advantageous to have in your programs?
**Answer:** Because it reduces code repeatablility and improves code readability and debugging.

2. **When does the code in a function execute: when the function is defined or when the function is called?**
**Answer:** when we create the function using def keyword we can say a function is defined and when we call that function in global scope we can say the function is called

3. **What statement creates function?**
**Answer:** def function_name(): creates a function

4. **What is the difference between a function and a function call?**
**Answer:** Function is created using def keyword followed by function name and parenthesis and called in global scope using function name and parenthesis (hello())

5. **How many global scope are there in a Python program? How many Local scopes?**
**Answer:** variable declared outside any local function is when global scope is created and when variable is declared in a function at that time local scope is created. 1 global scope and n number of local scope

6. **What happens to variables in a local scope when the function call returns?**
**Answer:** After the call the variable is destroyed

7. **What is return value? Can a return value be part of an expression?**
**Answer:** Return value is the optional value that a function returns when called. The function exits after the return statement. Yes a return value can be a part of an expression.

8. **If a function does not have a return statement, what is the return value of a call to that function?**
**Answer:** None

9. **How can you force a variable in a function to refer to the global variable?**
**Answer:** Using global keyword at the start of the function

10. **What is the data type of None?**
**Answer:** NoneType

11. **What does the import areallyourpetsnamederic statement do?**
**Answer:** Imports python module named areallyourpetsnamederic

12. **If you had a function named bacon() in a module named spam, how would you call it after importing spam?**
**Answer:** 
import spam
spam.bacon()

13. **How can you prevent a program from crashing when it gets an error?**
**Answer:** Using Exception Handling

14. **What goes in the try clause? and what goes in the except clause?**
**Answer:** 
try block: Put the code that might cause error
except block: If an error happens in the try block python immediately jumps to except block to run the fallback code. if no error happens this block is skipped
