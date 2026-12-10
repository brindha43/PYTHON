import pandas as pd

spending = [450, 600, 700, 800, 75000]

df_outlier = pd.DataFrame({
    "Spending": spending
})

Q1 = df_outlier["Spending"].quantile(0.25)
Q3 = df_outlier["Spending"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df_outlier[
    (df_outlier["Spending"] < lower) |
    (df_outlier["Spending"] > upper)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower limit:", lower)
print("Upper limit:", upper)
print("Outliers:")
print(outliers)