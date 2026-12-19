Flow control statement decides which python instruction to execute under which condition.

**Boolean Values**
Boolean data type only has two values: True and False lack the quotes you place around strings, and they alwasy starts with captial T or F, with the rest of the word in lowercase.

**Comparison Operators**
Comparison operators compare two values and evaluate down to a single Boolean value. 

Operators           Meaning
==                  Equal to
!=                  Not equal to
<                   Less than
>                   Greater than
<=                  Less than equal to
>=                  Greater than equal to

The difference between the == and = operators
- The == operator asks whether two values are the same as each other.
- The = operator puts the value on the right into the variable on the left.

**Boolean Operators**
The three Boolean operators (and, or and not) are used to compare Boolean values. Like comparison oeprators, they evaluate these expressions down to a Boolean value.

- AND: The and operator evaluates an expression to true if all boolean values are true; otherwise it evaluates to false.

The and Operator\u2019s Truth Table
Expression          Evaluates to...
True and True       True
True and False      False
False and True      False
False and False     False

- OR: On the other hand, the or operator evaluates an expression to True if either of the all Boolean values is True. If all are false, it evaluates to false

The or Operator's Truth Table
Expression          Evaluates to...
True or True        True
True or False       True
False or True       True
False or False      False

- NOT: Unlike and and or, the not operator operartes on only one boolean value (or expression). The not operator simply evaluates to the opposite Boolean value.

The not Operator's Truth Table
Expression          Evaluates to....
not True            False
not False           True

**Mixing Boolean and Comparison Operators**
Since the comparison operators evaluate to Boolean values, you can use
them in expressions with the Boolean operators.

While expressions like 4 < 5 aren't Boolean values, they are expressions that evaluate down to Boolean values.

**Elements of Flow Control**
Flow control statements often stsart with a part called the condition, and all are followed by a block of code called the clause.
**Conditions** The Boolean expressions you've seen so far could all be considered condions, which are the same thing as expressions; condition is just a more specific name in the context of flow control statements. Conditions always evaluate down to based on whether its condition is True or False and almost every flow control statement uses a condition.
**Blocks of Code** Lines of Python code can be grouped togehter in blocks. You can tell when a block begins and ends from the indentation of the lines of code.


**While Loop Statements**
You can make a block of code execute over and over again with a while statement. The code in while clause wil lbe executed as long as the while statement's condition is True.

Trapped in an infinite loop?
If you ever run a program that has bug causing it to get stuck in an infinite loop, press ctrl + c. This will send a keyboardinterrupt error to your program and cause it to stop immediately. 

**Exercise**
Run this program and give it some input. Until you claim to be Joe, it
shouldn\u2019t ask for a password, and once you enter the correct password, it
should exit.
Who are you?
I'm fine, thanks. Who are you?
Who are you?
Joe
Hello, Joe. What is the password? (It is a fish.)
Mary
Who are you?
Joe
Hello, Joe. What is the password? (It is a fish.)
swordfish
Access granted.

**Code**
while True:
	print('Who are you?')
	name = input()
	if (name != 'Joe'):
		continue
	print('Hello, Joe. What is the password? (It is a fish.)')
	password = input()
	if (password != 'swordfish'):
		continue
	print('Access Granted!')
	break

**Practice Questions**
1. **What are the two values of the Boolean data type? How do you write them?**
**Answer:** True and False

2. **What are the three Boolean operators?**
**Answer:** and, or, not

3. **Write out the truth tables of each Boolean operator (that is, every possible combination of Boolean values for the operator and what they evaluate to).**
**Answer:** 
The and Operator\u2019s Truth Table
Expression          Evaluates to...
True and True       True
True and False      False
False and True      False
False and False     False

The or Operator's Truth Table
Expression          Evaluates to...
True or True        True
True or False       True
False or True       True
False or False      False

The not Operator's Truth Table
Expression          Evaluates to....
not True            False
not False           True

4. **What do the following expressions evaluate to?**
(5 > 4) and (3 == 5)
not (5 > 4)
(5 > 4) or (3 == 5)
not ((5 > 4) or (3 == 5))
(True and True) and (True == False)
(not False) or (not True)
**Answer:** False, False, True, False, False, True

5. **What are the six comparison operators?**
**Answer:** ==, !=, >, <, >=, <=

6. **What is the difference between the equal to operator and the assignment operator?**
**Answer:** == checks the condition, = assigns the value

7. **Explain what a condition is and where you would use one.**
**Answer:** Condtions are the decisions we make, we use conditional statements when we want to perform decision making

8. **Identify the three blocks in this code:**
spam = 0
if spam == 10:
    print('eggs')
    if spam > 5:
        print('bacon')
    else:
        print('ham')
    print('spam')
print('spam')
**Answer:** 
if spam == 10:
    print('eggs')
    print('spam)

if spam > 5:
    print('bacon')

else:
    print('ham')

9. **Write code that prints Hello if 1 is stored in spam, prints Howdy if 2 is stored in spam, and prints Greetings! if anything else is stored in spam.**
**Answer:** 
print('Enter the Value: ')
spam = input()
if(spam == '1'):
	print('Hello')
elif(spam == '2'):
	print('Howdy')
else:
	print('Greetings')

10. What can you press if your program is stuck in an infinite loop?
**Answer:** Ctrl + C    

11. **What is the difference between break and continue?**
**Answer:** break exits the condition while continue skips the current iteration

12. **What is the difference between range(10), range(0, 10), and range(0, 10, 1) in a for loop**
**Answer:** 10 mean stop the loop before 1o, range(0,10) means start the loop at 0 and stop before 10 and range (0, 10, 1) means start the loop at 0 stop before 10 and keep 1 step argument (The number of intervals to skip).

13. **Write a short program that prints the numbers 1 to 10 using a for loop.Then write an equivalent program that prints the numbers 1 to 10 using a while loop.**
**Answer:** 
for loop:
    for i in range(11):
	print (i)

while loop:
    i = 0
while(i <= 10):
	print(i)
	i = i + 1

14. **If you had a function named bacon() inside a module named spam, how would you call it after importing spam?**
**Answer:**
import spam
spam.bacon()