import matplotlib.pyplot as plt
fig, axes = plt.subplots(1, 2, figsize=(10, 4))

axes[0].plot([1, 2, 3], [4, 6, 5])

axes[0].set_title('Line Plot')

axes[1].bar(['A', 'B', 'C'], [4, 6, 5])

axes[1].set_title('Bar Chart')

plt.tight_layout()

plt.show()