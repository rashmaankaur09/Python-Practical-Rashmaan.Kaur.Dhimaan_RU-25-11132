# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 4
# Question: 4.1
from collections import Counter
from datetime import datetime
from pathlib import Path
from string import punctuation
folder = Path(__file__).resolve().parent
levels = ['INFO', 'WARNING', 'ERROR']
with (folder/'server.log').open('w') as f:
    for i in range(20):
        f.write(f'2026-01-01 10:{i:02d}:00 {levels[i%3]} Request processed number {i}\n')
with (folder/'server.log').open('r') as f:
    data = f.read()
words = data.split()
common = Counter(w.lower().strip(punctuation) for w in words).most_common(5)
report = f'Lines: {len(data.splitlines())}\nWords: {len(words)}\nCharacters: {len(data)}\n'
for level in levels: report += f'{level}: {data.count(level)}\n'
report += f'Top words: {common}\n'
with (folder/'report.txt').open('w') as f: f.write(report)
with (folder/'audit.txt').open('a') as f: f.write(f'Executed {datetime.now()}\n')
print(report)
