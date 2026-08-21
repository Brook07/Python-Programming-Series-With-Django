class Fraction:

    # Parameterized constructor
    def __init__(self, x, y):
        self.num = x
        self.den = y

    def __str__(self): #magic method to print the object of the class
        return "{}/{}".format(self.num, self.den)

    def __add__(self, other):
        new_num = self.num * other.den + other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __sub__(self, other):
        new_num = self.num * other.den - other.num * self.den
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def __mul__(self, other):
        new_num = self.num * other.num
        new_den = self.den * other.den
        return Fraction(new_num, new_den)

    def convert_to_decimal(self):
        return self.num / self.den


# Create objects
fr1 = Fraction(1, 2)
fr2 = Fraction(1, 4)

# Print results
print("Fraction 1    :", fr1)
print("Fraction 2    :", fr2)

print("Addition      :", fr1 + fr2)
print("Subtraction   :", fr1 - fr2)
print("Multiplication:", fr1 * fr2)

print("Decimal of Fraction 1:", fr1.convert_to_decimal())