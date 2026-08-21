#----------1.Keywords----------------------
'''
1. Keywords

Keywords are reserved words that already have a special meaning in Python.

You cannot use keywords as variable names, function names, or class names.

Common Python Keywords
False
True
None
and
or
not
if
elif
else
for
while
break
continue
pass
def
return
class
import
from
try
except
finally
with
lambda
global
nonlocal
yield
Example
if 10 > 5:
    print("Hello")

Here, if is a keyword.

Invalid Example
if = 10

❌ Error because if is a reserved keyword.
'''

#------------2. Identifiers------------------

'''2. Identifiers

An identifier is the name given to:

Variables
Functions
Classes
Objects
Modules

Examples:

name = "Brook"

age = 21

def greet():
    pass

class Student:
    pass

Here:

name
age
greet
Student

are identifiers.'''

#Rules for writing identifiers
'''
Rule 1: Must start with a letter or underscore
Rule 2: Can contain letters, digits, and underscores
Rule 3: Cannot be a keyword
Rule 4: Case Sensitive(Python treats uppercase and lowercase letters differently.) eg: name and Name are different identifiers
Rule 5: No Special Characters
'''

'''Good Naming Examples
student_name = "Ram"

total_marks = 85

is_logged_in = True

calculate_area()

These are readable and follow Python conventions.'''