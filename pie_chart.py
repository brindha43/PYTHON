
import matplotlib.pyplot as plt

labels = ['Python', 'Java', 'Data Analytics']

values = [40, 35, 25]

plt.pie(values, labels=labels, autopct='%1.1f%%',

startangle=90)

plt.title('Course Preference')

plt.show()