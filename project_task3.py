import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Student': ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L'],
    'Department': ['CS', 'CS', 'CS', 'ECE', 'ECE', 'ECE', 'EEE', 'EEE', 'EEE', 'MECH', 'MECH', 'MECH'],
    'StudyHours': [2, 3, 5, 6, 4, 8, 7, 3, 9, 5, 6, 10],
    'Attendance': [90, 50, 80, 60, 95, 40, 85, 70, 55, 90, 45, 75],
    'AssignmentScore': [90, 85, 70, 60, 75, 40, 50, 80, 30, 65, 55, 20],
    'Marks': [45, 55, 68, 78, 60, 88, 82, 50, 95, 70, 75, 98]
}
df = pd.DataFrame(data)

corr = df[['StudyHours', 'Attendance', 'AssignmentScore', 'Marks']].corr()
print(corr)

plt.figure(figsize=(6, 4))


plt.imshow(corr, cmap='RdYlGn', vmin=-1, vmax=1)
plt.colorbar(label='Correlation')
plt.xticks(range(len(corr.columns)), corr.columns, rotation=30)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title('Correlation Matrix - Mild Colors')

for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):

        plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha='center', va='center', color='black', fontweight='bold')

plt.tight_layout()
plt.show()