import matplotlib.pyplot as plt

courses = ['Python Full Stack', 'Data Analytics',
'Java Full Stack']

learners = [42, 35, 28]

plt.barh(courses, learners)

plt.title('Learners by Course')

plt.xlabel('Number of Learners')

plt.show()