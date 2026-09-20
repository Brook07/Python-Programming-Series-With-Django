#----------1.Static vs Dynamic Typing---------------------

'''This refers to when the type of a variable is determined.

#static typing
Static Typing

In statically typed languages, you must specify the variable's type before using it.

Example (Java)

int age = 21;
String name = "Brook";

Once declared:

age = "Hello";

❌ Error

because age must always be an integer.'''

#Dynamic Typing

age = 21
name = "Brook"
print(type(age))

age = "Hello"
print(type(age))


#----------------------------------------2.Static vs Dynamic Binding----------------------------------------


'''Binding means connecting a name (or function call) to the actual implementation.

Static Binding

The decision is made before the program runs (compile time).

Example (C++):

class Animal{
public:
    void sound(){
        cout<<"Animal";
    }
};

The compiler already knows which sound() to call.'''


'''Dynamic Binding (Python)

Python decides during execution (runtime).'''

class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

animals = [Dog(), Cat()]

for animal in animals:
    animal.sound()