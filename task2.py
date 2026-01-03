import random
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi

def f(x):
    return x ** 2

a = 0
b = 2

x = np.linspace(-0.5, 2.5, 400)
y = f(x)

fig, ax = plt.subplots()
ax.plot(x, y, 'r', linewidth=2)

ix = np.linspace(a, b)
iy = f(ix)
ax.fill_between(ix, iy, color='gray', alpha=0.3)

ax.axvline(x=a, color='gray', linestyle='--')
ax.axvline(x=b, color='gray', linestyle='--')

ax.set_xlabel('x')
ax.set_ylabel('f(x)')
ax.set_title('Інтегрування f(x) = x² від 0 до 2')
ax.grid()

plt.show() 

N = 100_000
max_y = f(b)

count = 0
for _ in range(N):
    x_rand = random.uniform(a, b)
    y_rand = random.uniform(0, max_y)
    if y_rand <= f(x_rand):
        count += 1

area_mc = (count / N) * (b - a) * max_y
area_quad, error = spi.quad(f, a, b)

print(f"Monte Carlo result: {area_mc}")
print(f"Quad result: {area_quad}")
print(f"Difference: {abs(area_mc - area_quad)}")
