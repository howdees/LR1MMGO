import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

def f(x):
    return np.sqrt((2*x)**2 + 1.5 - np.cos(x)) - 1.1

root = fsolve(f, 0.5)[0]

print(f"Корень уравнения на отрезке [0, 1]: {root:.6f}")
print(f"Значение функции в корне: {f(root):.2e}")

x = np.linspace(0, 1, 300)
y = f(x)


plt.figure(figsize=(10, 6))
plt.plot(x, y, 'b-', linewidth=2, label=r'$f(x) = \sqrt{(2x)^2 + 1.5 - \cos(x)} - 1.1$')


plt.axhline(y=0, color='k', linestyle='-', alpha=0.3)
plt.axvline(x=0, color='k', linestyle='-', alpha=0.3)

plt.plot(root, 0, 'ro', markersize=8, label=f'Корень: x≈{root:.4f}')

plt.xlabel('x')
plt.ylabel('f(x)')
plt.title('График функции на отрезке [0, 1]')
plt.legend()
plt.grid(True, alpha=0.3)
plt.xlim(0, 1)

plt.text(0.02, 0.9, '𝒙 ∈ [𝟎, 𝟏]', transform=plt.gca().transAxes, 
         fontsize=12, bbox=dict(boxstyle="round,pad=0.3", facecolor="lightyellow"))

plt.show()