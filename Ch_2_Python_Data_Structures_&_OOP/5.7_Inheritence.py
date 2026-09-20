"""### Inheritance


- What is inheritance
Inheritance is a way of creating a new class from an existing class. 
The new class is called the derived class or child class, and the existing class is called the base class or parent class.
The derived class inherits attributes and methods from the base class, allowing for code reuse and the creation of more complex data structures.


- What gets inherited?
child class inherits all the attributes and methods of the parent class, except for private attributes and methods (those prefixed with double underscores).
"""

# Example

# parent
class User:

  def __init__(self):
    self.name = 'nitish'
    self.gender = 'male'

  def login(self):
    print('login')

# child
class Student(User):

  def __init__(self):
    self.rollno = 100

  def enroll(self):
    print('enroll into the course')

u = User()
s = Student()

print(s.name)
s.login()
s.enroll()
