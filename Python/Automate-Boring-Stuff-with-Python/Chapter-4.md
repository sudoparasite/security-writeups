**The List Data Type**
A list is a value that contains multiple values in an ordered sequence. The term list value refers to the list itself (Which is a value that can be stored in a variable or passed to a function like any other value).

```
>>> [1, 2, 3]
[1, 2, 3]
>>> ['cat', 'bat', 'rat', 'elephant']
['cat', 'bat', 'rat', 'elephant']
```

**Negative Indexes**
While indexes start at 0 and go up, you can also use negative integers for
the index. The integer value -1 refers to the last index in a list, the value -2
refers to the second-to-last index in a list, and so on.

**Getting Sublists with Slices**
Just as an index can get a single value from a list, a slice can get several values
from a list, in the form of a new list. A slice is typed between square brackets,
like an index, but it has two integers separated by a colon. Notice the differ-
ence between indexes and slices.
In a slice, the first integer is the index where the slice starts. The second
integer is the index where the slice ends. A slice goes up to, but will not
include, the value at the second index. A slice evaluates to a new list value.

**Getting a Lists Length with len()**
The len() function will return the number of values that are in a list value
passed to it, just like it can count the number of characters in a string value.

**Changing Values in a List with Indexes**
Normally a variable name goes on the left side of an assignment state-
ment, like spam = 42. However, you can also use an index of a list to change
the value at that index. For example, spam[1] = 'aardvark' means "Assign the
value at index 1 in the list spam to the string 'aardvark'."

**List Concatenation and List Replication**
The + operator can combine two lists to create a new list value in the same
way it combines two strings into a new string value. The * operator can also
be used with a list and an integer value to replicate the list.

**Removing Values from Lists with del Statements**
The del statement will delete values at an index in a list. All of the values
in the list after the deleted value will be moved up one index.

**The in and not in Operators**
You can determine whether a value is or isn\u2019t in a list with the in and not in
operators. Like other operators, in and not in are used in expressions and
connect two values: a value to look for in a list and the list where it may be
found. These expressions will evaluate to a Boolean value.

**Methods**
A method is the same thing as a function, except it is \u201ccalled on\u201d a value.
For example, if a list value were stored in spam, you would call the index()
list method (which I\u2019ll explain next) on that list like so: spam.index('hello').
The method part comes after the value, separated by a period.