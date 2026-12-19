# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 4
# Question: 4.3
import numpy as np
rng = np.random.default_rng(42)
a = rng.integers(10, 100, 120).reshape(30, 4)
weekly = a.reshape(3, 10, 4)
print('Shape:', a.shape, weekly.shape)
for axis in (0, 1):
    print('Axis', axis, 'sum', a.sum(axis=axis), 'mean', a.mean(axis=axis),
          'std', a.std(axis=axis), 'argmax', a.argmax(axis=axis))
print('First week:', weekly[0], 'First store:', a[:, 0])
print('Outliers:', a[a > np.percentile(a, 90)])
print('Daily percentage share:', a / a.sum(axis=1, keepdims=True) * 100)
b = a.astype(float)
b[0, 0] = -1
mask = b < 0
b[mask] = np.median(b[~mask])
print('Cleaned:', b)
