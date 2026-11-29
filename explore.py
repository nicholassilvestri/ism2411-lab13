# ISM2411 Lab 13- First DataFrame-Retail Sales Explorer

# Self-Assessment
#1. A boolean filter selects rows from a DataFrame based on a condition. It returns a Series of True/False values that can be used to index the DataFrame, allowing you to retrieve only the rows that meet the specified condition.
#2. The difference between df["revenue"] and df[["revenue"]] is that df["revenue"] returns a Series object containing the values of the "revenue" column, while df[["revenue"]] returns a DataFrame object containing the "revenue" column as a DataFrame with one column. The former is a one-dimensional array-like structure, while the latter is a two-dimensional tabular structure.
#3. Pandas makes it easy to analyze large datasets quickly, automate repetitive tasks, filter information, and perform calculations using Python

#---Exercise 1: Load it---
import pandas as pd
df=pd.read_csv('data/retail_sales.csv')
print("\nExercise 1: Load it")
print(df.head())
print("Shape:", df.shape)
print("Columns:", df.columns.tolist())
print("Data types:")
print(df.dtypes)

#---Exercise 2: Filter by region---
print("\nExercise 2: Filter by region")
south=df[df['region']=='South']
print("Number of South rows:", len(south))
print(south.head())

#---Exercise 3: Top 5 by revenue---
print("\nExercise 3: Top 5 by revenue")
top_five=df.sort_values('revenue', ascending=False).head(5)
print(top_five)

#---Exercise 4: Two-condition filter---
print("\nExercise 4: Two condition filter")
big_south=df[(df['region']=='South')& (df['revenue']>1000)]
print("Number of qualifying rows:", len(big_south))
print(big_south.head())

#---Exercise 5: A new column---
print("\nExercise 5: A new column")
df['per_unit']=df['revenue']/df['quantity']
print(df.head())
print("Mean per-unit price:", df['per_unit'].mean())

#---Exercise 6: Unique values---
print("\nExercise 6: Unique values")
print("Unique regions:")
print(df['region'].unique())
print("\nRegion counts:")
print(df['region'].value_counts())

#---Exercise 7: Select columns---
print("\nExercise 7: Select columns")
selected_columns=df[['region','product','revenue']]
print(selected_columns.shape)
print(selected_columns.head())

#---Exercise 8: Save---
print("\nExercise 8: Save")
df.to_csv('data/explored.csv', index=False)
print("Successfully saved explored.csv")
