a = 0b1100 #Binary Literals
b = 200 #Decimal Literal
c = 0o420 #Octal Literal
d = 0x2af #Hexadecimal Literal

#Float Literal
float_1 = 12.5
float_2 = 2.5e2 # 2.5 * 10^2
float_3 = 2.5e-3 # 2.5 * 10^-3

#Complex Literal
x = 2.71j

print(a, b, c, d)
print(float_1, float_2, float_3)
print(x, x.imag, x.real)

# imaginary part demo
x = 1+2.71j
print(x.imag)
print(x.real)