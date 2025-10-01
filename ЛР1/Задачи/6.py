import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from scipy.optimize import fsolve

def f(x):
    return np.sqrt((2*x)**2 + 1.5 - np.cos(x)) - 1.1

root = fsolve(f, 0.5)[0]
print(f"Корень уравнения на отрезке [0, 1]: {root:.6f}")

x = np.linspace(0, 1, 300)
y = f(x)

fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(x, y, 'b-', linewidth=2, label=r'$f(x) = \sqrt{(2x)^2 + 1.5 - \cos(x)} - 1.1$')
ax.axhline(0, color='gray', linestyle='--', alpha=0.7)
ax.axvline(0, color='gray', linestyle='--', alpha=0.7)

ax.set_xlabel('x', fontsize=12)
ax.set_ylabel('f(x)', fontsize=12)
ax.set_title('Анимация движения точки по графику функции', fontsize=14)
ax.set_xlim(0, 1)
ax.set_ylim(min(y) - 0.1, max(y) + 0.1)
ax.grid(True, alpha=0.3)
ax.legend()

point, = ax.plot([], [], 'ro', markersize=8)

def update(frame):
    x_val = x[frame]
    y_val = y[frame]
    point.set_data([x_val], [y_val])
    return point,

ani = FuncAnimation(fig, update, frames=len(x), interval=20, blit=True, repeat=True)

ani.save("6.gif", writer='pillow', fps=30)

plt.show()