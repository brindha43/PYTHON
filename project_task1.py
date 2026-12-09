import pandas as pd
import matplotlib.pyplot as plt


data = {
    'Maths':   [95, 88, 70, 55, 40, 30],
    'Science': [92, 85, 72, 58, 42, 32],
    'English': [30, 45, 60, 75, 88, 95],
    'Sports':  [90, 40, 85, 50, 95, 45],
    'Mobile_Hours': [1, 2, 4, 5, 7, 8]
}
df = pd.DataFrame(data)


print("--- FIRST FIVE ROWS ---")
print(df.head())


print("\n--- SHAPE (Rows, Columns) ---")
print(df.shape)


print("\n--- INFO ---")
print(df.info())
print("\nColumn Names:", list(df.columns))
print("\nData Types:")
print(df.dtypes)

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())
print("Total Missing Values:", df.isnull().sum().sum())


print("\n--- DUPLICATES ---")
print("Duplicate Rows:", df.duplicated().sum())


print("\n--- DESCRIPTIVE STATISTICS ---")
print(df.describe())




numeric_df = df.select_dtypes(include='number')
corr = numeric_df.corr()
print("\n--- CORRELATION TABLE ---")
print(corr)


plt.figure(figsize=(7, 5))
plt.imshow(corr, cmap='coolwarm', vmin=-1, vmax=1)
plt.colorbar(label='Correlation')
plt.xticks(range(len(corr.columns)), corr.columns, rotation=45)
plt.yticks(range(len(corr.columns)), corr.columns)
plt.title('Correlation Heatmap')

for i in range(len(corr.columns)):
    for j in range(len(corr.columns)):
        plt.text(j, i, f"{corr.iloc[i, j]:.2f}", ha='center', va='center', color='white', fontweight='bold')

plt.tight_layout()
plt.show()