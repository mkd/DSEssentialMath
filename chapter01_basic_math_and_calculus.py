### Chapter 1: Basic Math and Calculus

import math
from sympy import *
from sympy.plotting import plot3d



## Number theory
NaturalNumbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

WholeNumbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

Integers = [-3, -2, -1, 0, 1, 2, 3]

RationalNumbers = [1/2, 1/3, 1/4, 1/5]

IrrationalNumbers = [math.pi, math.e, math.sqrt(2)]

RealNumbers = RationalNumbers + IrrationalNumbers

#ImaginaryNumbers = ComplexNumbers = math.sqrt(-1)


## Functions: describe a relation between two variables
# f(x) = 2x + 1
def f(x):
    return 2*x + 1

# plot f(x) = 2x + 1
x = symbols('x')
f = 2*x + 1
plot(f)

# plot f(x) = x^2 + 1
x = symbols('x')
f = x**2 + 1
plot(f)

# plot f(x, y) = 2x + 3y
x, y = symbols('x y')
f = 2*x + 3*y
plot3d(f)


## Summation
# summation ∑
summation = sum(2*i for i in range(1, 6))
print(summation)

# summation ∑ of variables Xi
x = [1, 3, 7, 9]
n = len(x)
summation = sum(10*x[i] for i in range(0, n))
print(summation)

# using Sympy Sum() for summations
i, n = symbols('i n')
summation = Sum(2*i, (i, 1, n)) # iterate each element i from 1 to n,  then multiply and sum
up_to_5 = summation.subs(n, 5) # specify n=5 and iterate
print(up_to_5.doit()) # subs() is "lazy", so we need to call doit() to perform the operation



