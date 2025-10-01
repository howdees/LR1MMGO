import numpy as np
import matplotlib.pyplot as plt

a = 2  

phi = np.linspace(-1, 1, 1000)


r = 2 * a * (np.sin(phi)**2) / np.cos(phi)

fig, ax = plt.subplots(subplot_kw={'projection': 'polar'})
ax.plot(phi, r, linewidth=2, label=r'$r = 2a \frac{\sin^2(\phi)}{\cos(\phi)}$')

ax.set_title('Циссоида в полярной системе координат', va='bottom', pad=20)
ax.grid(True)
ax.legend(loc='upper right')

plt.show()
