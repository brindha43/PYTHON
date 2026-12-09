import matplotlib.pyplot as plt
plt.plot([1, 2, 3], [5, 7, 6])

plt.title('Sample Chart')

plt.savefig('sample_chart.png', dpi=300,

bbox_inches='tight')

plt.show()