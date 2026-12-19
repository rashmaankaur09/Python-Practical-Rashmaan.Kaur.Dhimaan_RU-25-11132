# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 1
# Question: 1.3
students = ()
for i in range(int(input('Number of students: '))):
    roll = input('Roll: ')
    name = input('Name: ')
    marks = tuple(map(float, input('Four marks out of 100: ').split()))
    if len(marks) != 4 or any(m < 0 or m > 100 for m in marks):
        raise ValueError('Enter four marks between 0 and 100')
    students += ((roll, name, marks),)
if not students:
    raise ValueError('No students')
results = []
for roll, name, marks in students:
    total = sum(marks)
    pct = total / 4
    grade = 'F' if min(marks)<40 else 'A' if pct>=80 else 'B' if pct>=70 else 'C' if pct>=60 else 'D'
    results.append((pct, name))
    print(f'{roll} {name}: {total:.1f} {pct:.1f}% {grade}')
print('Topper:', max(results)[1], 'Lowest:', min(results)[1])
print('Subject averages:', [sum(s[2][i] for s in students)/len(students) for i in range(4)])
print('Passed:', sum(min(s[2])>=40 for s in students))
print('Ranking:', tuple(n for _, n in sorted(results, reverse=True)))
