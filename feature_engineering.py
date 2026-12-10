import pandas as pd

data = {
    "Customer": ["C101", "C102", "C103"],
    "Total_Spending": [12000, 6000, 15000],
    "Orders": [4, 3, 5]
}

df_feature = pd.DataFrame(data)

df_feature["Average_Order_Value"] = (
    df_feature["Total_Spending"] / df_feature["Orders"]
)

print(df_feature)
