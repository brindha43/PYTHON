from sklearn.preprocessing import MinMaxScaler

data = [
    [8, 4500],
    [1, 500],
    [5, 2800]
]

scaler = MinMaxScaler()

scaled_data = scaler.fit_transform(data)

print(scaled_data)
