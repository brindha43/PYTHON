import pandas as pd

df = pd.DataFrame({

'Hours': [1, 2, 3, 4, 5],

'Marks': [40, 50, 60, 65, 80]

})

print(df.describe())