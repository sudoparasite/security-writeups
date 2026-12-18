You can compute expressions with a calculator or type string concatena-
tions with a word processor. You can even do string replication easily by
copying and pasting text. But expressions, and their component values\u2014
operators, variables, and function calls\u2014are the basic building blocks
that make programs. Once you know how to handle these elements, you
will be able to instruct Python to operate on large amounts of data for you.
It is good to remember the different types of operators (+, -, *, /, //, %,
and ** for math operations, and + and * for string operations) and the three
data types (integers, floating-point numbers, and strings) introduced in this
chapter.
A few different functions were introduced as well. The print() and input()
functions handle simple text output (to the screen) and input (from the key-
board). The len() function takes a string and evaluates to an int of the num-
ber of characters in the string. The str(), int(), and float() functions will
evaluate to the string, integer, or floating-point number form of the value
they are passed.

**Exercise**

1. **Which of the following are operators, and which are values?**
*
'hello'
-88.8
-
/
+
5
**Answer:** Operators: *, -, /, +; Values: 'hello', -88.8, 5

2. **Which of the following is a variable, and which is a string?**
spam
'spam'
**Answer:** Variable: spam; String: 'spam'

3. **Name three data types.**
**Answer:** integer, float, string, boolean, double

4. **What is an expression made up of? What do all expressions do?**
**Answer:** Expression consist of values and operators and they can always evaluate

5. **This chapter introduced assignment statements, like spam = 10. What is the difference between an expression and a statement?**
**Answer:** Expressions evaluate, assignment statements assigns values to a variable

6. **What does the variable bacon contain after the following code runs?**
bacon = 20
bacon + 1
**Answer:** 21

7. **What should the following two expressions evaluate to?**
'spam' + 'spamspam'
'spam' * 3
**Answer:** spamspamspam

8. **Why is eggs a valid variable name while 100 is invalid?**
**Answer:** variables can't start with digits

9. **What three functions can be used to get the integer, floating-point number, or string version of a value?**
**Answer:** int() float() string()

10. **Why does this expression cause an error? How can you fix it?**
'I have eaten ' + 99 + ' burritos.'
**Answer:** because stings cannot be concatenated with integers the correct expression would be:' I have eaten ' + '99' + ' burritos.'