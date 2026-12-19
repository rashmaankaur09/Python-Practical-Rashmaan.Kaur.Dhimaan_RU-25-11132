# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 5
# Question: 5.1
import pandas as pd
from pathlib import Path
folder = Path(__file__).resolve().parent
rows = [[i, '2026-01-01', 'East' if i%2 else 'West', 'A' if i%3 else 'B',
         'Pen', i%5+1, 20] for i in range(1,16)]
df = pd.DataFrame(rows, columns=['Order_ID','Date','Region','Category','Product','Units_Sold','Unit_Price'])
df.loc[0, 'Units_Sold'] = None
df.loc[1, 'Region'] = None
df = pd.concat([df, df.iloc[[2,3]]], ignore_index=True)
df.to_csv(folder/'sales_input.csv', index=False)
df = df.drop_duplicates().copy()
df['Units_Sold'] = df['Units_Sold'].fillna(df['Units_Sold'].median())
df['Region'] = df['Region'].fillna(df['Region'].mode()[0])
df['Total_Sales'] = df['Units_Sold'] * df['Unit_Price']
print(df.loc[df.Region=='East'])
print(df.iloc[:3])
print(df.groupby(['Region','Category']).Total_Sales.agg(['sum','mean','count']))
print(df.describe())
df.to_csv(folder/'sales_clean.csv', index=False)
