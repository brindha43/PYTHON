import matplotlib.pyplot as plt

days = [1, 2, 3, 4, 5]
temperature = [29, 31, 30, 33, 35]

plt.plot(days, temperature, marker='o')
plt.title('Temperature Across 5 Days')
plt.xlabel('Day')
plt.ylabel('Temperature (C)')
plt.grid(True)
plt.show()