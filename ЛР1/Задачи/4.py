import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

x = np.linspace(-2, 2, 100)
y = np.linspace(-2, 2, 100)
X, Y = np.meshgrid(x, y)


Z = 2 * X**2 - Y**3


fig = plt.figure(figsize=(12, 9))
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(X, Y, Z, 
                         cmap='viridis',      
                         alpha=0.9,           
                         linewidth=0,         
                         antialiased=True)    


fig.colorbar(surface, ax=ax, shrink=0.5, aspect=20, label='z значения')

ax.set_xlabel('X ось', fontsize=12, labelpad=10)
ax.set_ylabel('Y ось', fontsize=12, labelpad=10)
ax.set_zlabel('Z ось', fontsize=12, labelpad=10)

ax.set_title('Трехмерный график функции: z = 2x² - y³', 
             fontsize=14, pad=20)

ax.view_init(elev=30, azim=45)

ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()
