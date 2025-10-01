import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

n = 10

i_index = np.arange(n)
j_index = np.arange(n)

I, J = np.meshgrid(i_index, j_index, indexing='ij')

A = (I + 5) * (J - 1)

fig = plt.figure(figsize=(10, 8))
ax = fig.add_subplot(111, projection='3d')

surface = ax.plot_surface(I, J, A, 
                         cmap='viridis',      
                         alpha=0.9,          
                         linewidth=0.5,       
                         edgecolor='black',   
                         antialiased=True)    


fig.colorbar(surface, ax=ax, shrink=0.5, aspect=20, label='Значения A[i,j]')

ax.set_xlabel('Индекс i', fontsize=12, labelpad=10)
ax.set_ylabel('Индекс j', fontsize=12, labelpad=10)
ax.set_zlabel('A[i,j]', fontsize=12, labelpad=10)

ax.set_title('Поверхность матрицы A: A[i,j] = (i+5)*(j-1)', fontsize=14, pad=20)

ax.view_init(elev=30, azim=45)

ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()