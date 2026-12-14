import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

data = {
    'Study_Hours': [2, 4, 5, 1, 6, 3, 7, 4],
    'Attendance': [65, 80, 90, 55, 95, 75, 98, 82],
    'Department': ['IT', 'CSE', 'IT', 'ECE', 'CSE', 'ECE', 'IT', 'CSE'],
    'Marks': [55, 72, 88, 45, 92, 68, 96, 78]
}
df = pd.DataFrame(data)
print(df)
print(df.head())
print(df.info())
print(df.describe())
print(df.isnull().sum())
print(df.duplicated().sum())

df.loc[2, 'Attendance'] = None
print(df.isnull().sum())
median_attendance = df['Attendance'].median()
df['Attendance'] = df['Attendance'].fillna(median_attendance)
print(df['Attendance'])

df_encoded = pd.get_dummies(df, columns=['Department'], dtype=int)
print(df_encoded.head())

X = df_encoded.drop(columns=['Marks'])
y = df_encoded['Marks']
print('X columns:', X.columns.tolist())
print('y values:', y.tolist())

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
print('Train:', X_train.shape, y_train.shape)
print('Test :', X_test.shape, y_test.shape)

numeric_cols = ['Study_Hours', 'Attendance']
scaler = StandardScaler()
X_train = X_train.copy()
X_test = X_test.copy()
X_train[numeric_cols] = scaler.fit_transform(X_train[numeric_cols])
X_test[numeric_cols] = scaler.transform(X_test[numeric_cols])
print(X_train)
print(X_test)