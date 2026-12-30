import pandas as pd
import numpy as np
#open the flipkart file
df=pd.read_csv('Flipkart_Mobiles.csv')
df.drop_duplicates(inplace=True)
print(df.head())
df['Rating']=df['Rating'].fillna(0)
df['Memory']=df['Memory'].fillna('Not Specified')
df['Storage']=df['Storage'].fillna('Not Specified')

df['Brand']=(
    df['Brand']
    .str.strip()
    .str.title()
)
df['Color']=(
    df['Color']
    .str.strip()
    .str.title()
)

df['Discount Amount']=df['Original Price']-df['Selling Price']
df['Discount %']=round(df['Discount Amount']/df['Original Price']*100,2)

print(df.head())
print(df.dtypes)
df.to_csv('Flipkart_Mobiles_Cleaned.csv',index=False)