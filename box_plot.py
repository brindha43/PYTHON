
import matplotlib.pyplot as plt

marks = [45, 50, 55, 60, 62, 65, 68, 70, 72, 75, 95]

plt.boxplot(marks)

plt.title('Marks: Box Plot')

plt.ylabel('Marks')

plt.show()