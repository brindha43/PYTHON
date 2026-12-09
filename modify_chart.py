import matplotlib.pyplot as plt
plt.figure(figsize=(8, 4))

plt.plot([1, 2, 3, 4], [10, 15, 13, 20],

marker='o', label='Actual')

plt.plot([1, 2, 3, 4], [8, 12, 16, 18],

marker='s', label='Target')

plt.title('Actual vs Target')

plt.xlabel('Quarter')

plt.ylabel('Value')

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.show()