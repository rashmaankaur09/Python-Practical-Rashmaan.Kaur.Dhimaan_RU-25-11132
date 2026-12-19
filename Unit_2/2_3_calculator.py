# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 2
# Question: 2.3
import math
class NegativeSqrtError(ValueError):
    pass
history = []
def calculate(op, a, b):
    if op == '+': return a+b
    if op == '-': return a-b
    if op == '*': return a*b
    if op == '/': return a/b
    if op == 'pow': return math.pow(a,b)
    if op == 'sqrt':
        if a < 0: raise NegativeSqrtError('Negative square root')
        return math.sqrt(a)
    if op == 'log': return math.log(a)
    if op == 'sin': return math.sin(a)
    if op == 'cos': return math.cos(a)
    if op == 'tan': return math.tan(a)
    raise ValueError('Invalid operation')
while True:
    try:
        op = input('+, -, *, /, pow, sqrt, log, sin, cos, tan or exit: ')
        if op == 'exit': break
        a = float(input('First number (angles in radians): '))
        b = float(input('Second number: ')) if op in ('+', '-', '*', '/', 'pow') else 0
        result = calculate(op, a, b)
    except (ValueError, ZeroDivisionError, OverflowError) as e:
        print('Error:', e)
    else:
        history.append((op, a, b, result))
        print(result)
    finally:
        print('Audit: valid calculations =', len(history))
print(history)
