# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 1
# Question: 1.2
import re
s = input('Paragraph: ')
p = input('Password: ')
words = s.split()
print('Words:', len(words), 'Sentences:', len(re.findall(r'[.!?]+', s)))
print('Upper, lower, digits, symbols, spaces:',
      sum(c.isupper() for c in s), sum(c.islower() for c in s),
      sum(c.isdigit() for c in s), sum(not c.isalnum() and not c.isspace() for c in s),
      sum(c.isspace() for c in s))
print('Palindromes:', [w for w in words if w.lower() == w.lower()[::-1]])
print('Reversed:', [w[::-1] for w in words])
print('Masked preview:', s[:3] + '*' * max(0, len(s)-3))
rules = [len(p)>=10, any(c.isupper() for c in p) and any(c.islower() for c in p),
         any(c.isdigit() for c in p), any(not c.isalnum() and not c.isspace() for c in p),
         not any(c.isspace() for c in p)]
print('Password score:', sum(rules), '/ 5')
