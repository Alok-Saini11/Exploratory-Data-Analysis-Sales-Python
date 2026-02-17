import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import seaborn as sns

# 1️ Data Cleaning

# Missing values ka count nikalo har column me.
df = pd.read_csv('data.csv', encoding='latin1')
print(df.head())

x = df.isnull().sum()
print(x)

'''# CustomerID missing rows ko drop karo aur negative Quantity wale records identify karo.
y = df.dropna(subset=['CustomerID'])
print(y)

negative = 0
for x in df['Quantity']:
    if x < 0:
        negative += 1
print("negative quantity:",negative)        

# 2️ Total Revenue Calculation

# Ek naya column banao:
# Revenue = Quantity * UnitPrice
df['Revenue'] = df['Quantity'] * df['UnitPrice']
print(df.columns)

# Overall total revenue calculate karo.
x = df['Revenue'].sum()
print("total revenue:",x)

# 3️ Top 10 Selling Products

# Quantity ke basis par top 10 most sold StockCode / Description find karo.
x = (df.groupby('StockCode')['Quantity'].sum())
y =(x.sort_values(ascending=False).head(10))
print("top 10:",y)

# Bar chart plot karo.
sns.barplot(x=y.index,y=y.values)
plt.show()

# 4️ Country-wise Revenue Analysis

# Har country ka total revenue nikalo.
total_revenue = df.groupby('Country')['Revenue'].sum()
print("Total revenue:",total_revenue)

# Top 5 revenue generating countries ka pie chart banao.
country = total_revenue.sort_values(ascending=False).head(5)
x = country.values
lab = country.index
plt.pie(x,labels=lab)
plt.show()

# 5️ Monthly Sales Trend

# InvoiceDate ko datetime me convert karo.
z = (pd.to_datetime(df['InvoiceDate']))
print(z)

# Month-wise revenue calculate karo.
order = [
    'January','February','March','April','May','June',
    'July','August','September','October','November','December'
]
month = z.dt.month_name()
x = df.groupby(pd.Categorical(month,categories=order,ordered=True))['Revenue'].sum()
print(x)

# Line chart se trend visualize karo.
sns.lineplot(x=x.index,y=x.values)
plt.show()

# 6️ Best Customers (RFM style)

# Top 10 customers find karo jinhone sabse zyada revenue generate kiya.
customer = df.groupby('CustomerID')['Revenue'].sum()
y = customer.sort_values(ascending=False).head(10)
print(y)

# Bar plot banao.
sns.barplot(x=y.index,y=y.values)
plt.show()

# 7️ Order Size Analysis

# Har invoice ka total bill amount calculate karo.
df['Bill_amount'] = df['Quantity'] * df['UnitPrice']
total_bill = df.groupby('InvoiceNo')['Bill_amount'].sum()
print(total_bill)

# Distribution plot (histogram / KDE) banao.
sns.displot(total_bill,bins = 100,kde=True)
plt.show()

# 8️ Product Price vs Quantity Relationship

# Scatter plot banao: UnitPrice vs Quantity.
sns.scatterplot(x=df['UnitPrice'],y=df['Quantity'])
plt.show()

# Check karo kya expensive products kam quantity me bikte hain?

# 9️ Outlier Detection

# Quantity aur UnitPrice ke outliers find karo using boxplot.
sns.boxplot(x=df['Quantity'])
plt.show()

sns.boxplot(x=df['UnitPrice'])
plt.show()'''

# Extreme values ko identify karo.
x = df['Quantity'].quantile(.25)
y = df['UnitPrice'].quantile(.75)
x_1 = x - y
low = x - 1.5 * x_1
up = y - 1.5 * x_1

quan = df[(df['Quantity']<low)|(df['UnitPrice']>up)]

print("quantity:",quan.head(5))

# 10 Business Insight Question
# Weekday vs Weekend sales compare karo:
# Kaunse din sabse zyada revenue aata hai?
# Seaborn heatmap banao: Day vs Hour of purchase.

df['Day'] = df['InvoiceDate'].dt.day_name()
df['']
