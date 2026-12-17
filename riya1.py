Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print("hello python")
hello python
>>> print("MSBTE")
MSBTE
>>> a=5
>>> b=7
>>> print("a+b")
a+b
>>> a=10
>>> b=6
>>> print(a+b)
16
>>> x=4
>>> y=2
>>> print(x-y)
2
>>> a=4
>>> b=5
>>> print(a*b)
20
>>> x=10
>>> y=2
>>> print(x/y)
5.0
>>> a=3
>>> b=4
>>> print(a>b)
False
>>> a=5
>>> b=8
>>> print(a<b)
True
>>> x=5
>>> y=5
>>> print(x==y)
True
>>> area=2*3.14*r(r+h)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    area=2*3.14*r(r+h)
NameError: name 'r' is not defined
>>> r=5
>>> h=7
>>> pi=3.14
>>> area= 2 * pi * r (r+h)
Traceback (most recent call last):
  File "<pyshell#30>", line 1, in <module>
    area= 2 * pi * r (r+h)
TypeError: 'int' object is not callable
>>> 
... 
... r = float(2.14)
... h = float(4.2)
... 
... area = 2 * pi * r * (r + h)
... 
... print("Total surface area of cylinder =", area)
SyntaxError: multiple statements found while compiling a single statement
>>> SyntaxError: multiple statements found while compiling a single statement
import math

r = float(input("Enter the radius of cylinder: "))
h = float(input("Enter the height of cylinder: "))

area = 2 * math.pi * r * (r + h)

print("Total surface area of cylinder =", area)
5.4
SyntaxError: invalid syntax


r = float(input("Enter the radius of cylinder: "))
enter radius:5
h = float(input("Enter the height of cylinder: "))
enter height:10
pi:3.14

area = 2 * math.pi * r * (r + h)

print("Total Surface Area of Cylinder =", area)
SyntaxError: multiple statements found while compiling a single statement
r = float(input("Enter radius: "))
h = float(input("Enter height: "))

pi = 3.14

csa = 2 * pi * r * h
tsa = 2 * pi * r * (r + h)
volume = pi * r * r * h

print("Curved Surface Area =", csa)
print("Total Surface Area =", tsa)
print("Volume =", volume)
SyntaxError: multiple statements found while compiling a single statement
r = float(input("Enter radius: "))
Enter radius: 5
h = float(input("Enter height: "))
Enter height: 8
pi = 3.14
tsa = 2 * pi * r * (r + h)
volume = pi * r * r * h
print("Total Surface Area =", tsa)
SyntaxError: multiple statements found while compiling a single statement
