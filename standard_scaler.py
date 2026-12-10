from sklearn.preprocessing import StandardScaler

spending = [[1000], [2000], [3000], [4000], [5000]]

scaler = StandardScaler()

result = scaler.fit_transform(spending)

print(result)
