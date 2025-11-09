import pandas as pd
import numpy as np

df = pd.read_csv(r"C:\Users\Monu Verma\OneDrive\Desktop\end to end project DA\customer_shopping_behavior.csv")
# print(df)

df.info()

df.describe()           #gives u only the numerical data
df.describe(include="all")

#check the missing values
print(df.isnull().sum())

# remove the the missing values
df['Review Rating'] = df.groupby("Category")['Review Rating'].transform(lambda x : x.fillna(x.median()))
df.isnull().sum()

print(df.head())

#replace or transform all the columns as  lowercase and space with underscore, first letter as capital
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(" ", "_")

#first letter capital
df.columns = df.columns.str.capitalize()
df = df.rename(columns={'Purchase_amount_(usd)': 'Purchase_amount'})
print(df.columns)

#create a column age group 
label = ['Young Adult', 'Adult', 'Middle-Age', 'Senior']
#it divides into 4 part accoriding to age
df['age_group'] = pd.qcut(df['Age'], q = 4, labels=label)

# print(df[['Age', 'age_group']].head(10))

print(df['Frequency_of_purchases'].unique())
#working the the frequency working with the text makes analysis harder, espically with matrix, or comparing the data
#we will convert it into text format
frequency_mapping = {
    'Fortnightly' : 14,
    'Weekly' : 7,
    'Annually' : 365,
    'Quarterly' : 90,
    'Bi-Weekly' : 14,
    'Monthly': 30,
    'Every 3 Months' : 90
}

df['frequency_mapping_days'] = df['Frequency_of_purchases'].map(frequency_mapping)
print(df[["frequency_mapping_days", "Frequency_of_purchases"]].head())

#check the discount applied and promoode both should be same
print((df['Promo_code_used'] == df['Discount_applied']).all())

df = df.drop('Promo_code_used', axis = 1)
print(df.columns)