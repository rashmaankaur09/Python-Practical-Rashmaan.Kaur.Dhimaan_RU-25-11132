# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 2
# Question: 2.2
from math import sqrt
count = 0
def factorial(n):
    global count
    count += 1
    return 1 if n <= 1 else n * factorial(n-1)
def fib(n):
    return n if n < 2 else fib(n-1)+fib(n-2)
def recursive_sum(a):
    return 0 if not a else a[0]+recursive_sum(a[1:])
def discount(x, rate=0.1):
    return x*(1-rate)
a = list(map(int, input('Numbers: ').split()))
print('Sum:', recursive_sum(a))
print('Nonnegative:', list(filter(lambda x: x>=0, a)))
print('Evens:', list(filter(lambda x: x%2==0, a)))
print('Squares:', list(map(lambda x: x*x, a)))
print('Discount:', list(map(lambda x: discount(x, rate=0.2), a)))
n = int(input('Small nonnegative n: '))
if not 0 <= n <= 20:
    raise ValueError('Use 0 to 20')
print('Factorial:', factorial(n), 'Fibonacci:', [fib(i) for i in range(n)])
print('Factorial calls:', count)
