import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(figsize=(10, 6), facecolor='lightblue')

ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis('off')

rect = plt.Rectangle((0, 0), 10, 6, facecolor='navy', alpha=0.8)
ax.add_patch(rect)

circle = plt.Circle((5, 3), 2, fill=True, color='gold', alpha=0.9)
ax.add_patch(circle)

ax.text(5, 3.5, 'Алоян', fontsize=24, fontweight='bold', 
        color='darkred', ha='center', va='center', 
        fontfamily='serif')

ax.text(5, 2.5, 'ПРИ-123', fontsize=18, fontweight='bold',
        color='darkblue', ha='center', va='center',
        fontfamily='sans-serif')

decorative_circle = plt.Circle((5, 3), 2.2, fill=False, 
                              color='white', linewidth=3, 
                              linestyle='--')
ax.add_patch(decorative_circle)

plt.savefig('logo_7.png', dpi=300, bbox_inches='tight', 
            facecolor='lightblue', edgecolor='none')
plt.show()