import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Student': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L'],
    'Department': ['CS', 'CS', 'CS', 'ECE', 'ECE', 'ECE', 'EEE', 'EEE', 'EEE', 'MECH', 'MECH', 'MECH'],
    'StudyHours': [2, 3, 5, 6, 4, 8, 7, 3, 9, 5, 6, 10],
    'Marks': [45, 55, 68, 78, 60, 88, 82, 50, 95, 70, 75, 98]
}
df = pd.DataFrame(data)
avg_marks = df.groupby('Department')['Marks'].mean()

# 4 graph um orey figure la - 2 mela, 2 keela
fig, axes = plt.subplots(2, 2, figsize=(10, 8))
fig.suptitle('Task 2 - All Graphs Together', fontsize=14, fontweight='bold')

# 1. HISTOGRAM
axes[0, 0].hist(df['Marks'], bins=5, edgecolor='black')
axes[0, 0].set_title('1. Histogram of Marks')
axes[0, 0].set_xlabel('Marks')
axes[0, 0].set_ylabel('Students')

# 2. BAR CHART
axes[0, 1].bar(avg_marks.index, avg_marks.values, color=['skyblue', 'orange', 'lightgreen', 'pink'], edgecolor='black')
axes[0, 1].set_title('2. Avg Marks by Department')
axes[0, 1].set_xlabel('Department')
axes[0, 1].set_ylabel('Avg Marks')

# 3. SCATTER PLOT
axes[1, 0].scatter(df['StudyHours'], df['Marks'], color='red', edgecolor='black', s=80)
axes[1, 0].set_title('3. Study Hours vs Marks')
axes[1, 0].set_xlabel('Study Hours')
axes[1, 0].set_ylabel('Marks')
axes[1, 0].grid(True)

# 4. BOX PLOT
axes[1, 1].boxplot(df['Marks'], patch_artist=True)
axes[1, 1].set_title('4. Box Plot of Marks')
axes[1, 1].set_ylabel('Marks')
axes[1, 1].grid(True)

plt.tight_layout()
plt.show()