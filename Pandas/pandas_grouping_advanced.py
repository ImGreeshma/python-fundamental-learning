import pandas as pd
"""
sales_data = {
    "region" : ['East', 'East', 'West', 'West', 'East', 'West'],
    "category": ['Electronics', 'Furnitures','Electronics', 'Furnitures','Electronics', 'Furnitures'],
    "sales" : [5000, 2500, 2000, 3000, 1500, 6000]
}
sales = pd.DataFrame(sales_data)
print("------------------------------------------------------------------------------------")
# custom functions
def sales_range(x):
    return x.max() - x.min()

def above_3000(x):
    return (x > 3000).sum()

result = sales.groupby("region")["sales"].agg(
    ['mean',sales_range , above_3000]
)

print(result)
print("------------------------------------------------------------------------------------")
# groupby with multiple columns Vs Pivot table

# Using Groupby - The result looks like
# region  category   
# East    Electronics    6500
#         Furnitures     2500
# West    Electronics    2000
#         Furnitures     9000
print(sales.groupby(["region","category"])["sales"].sum())


# Using PIVOT TABLE - The result looks like
# category  Electronics  Furnitures
# region
# East             6500        2500
# West             2000        9000

pivot = pd.pivot_table(sales,
    values = "sales",
    index= "region",
    columns= "category",
    aggfunc= "sum"

)
print(pivot)

print("------------------------------------------------------------------------------------")
data = {
    "date": ["2024-01-01","2024-01-01","2024-01-02","2024-01-02","2024-01-03"],
    "salesperson": ["John","Mary","John","Mary","John"],
    "product": ["Laptop","Mouse","Keyboard","Laptop","Monitor"],
    "amount": [1200,25,75,1150,300]
}

sales_data = pd.DataFrame(data)

print(sales_data.groupby("salesperson")["amount"].sum().sort_values(ascending=False))
print("------------------------------------------------------------------------------------")
"""
orders = {
    'order_id': list(range(1, 13)),
    'category': ['Electronics', 'Clothing', 'Electronics', 'Home'] * 3,
    'region': ['North', 'North', 'South', 'South'] * 3,
    'revenue': [1200, 300, 1500, 450, 1100, 280, 1600, 500, 1300, 320, 1400, 480],
    'quantity': [2, 5, 3, 2, 2, 6, 3, 2, 2, 4, 3, 2]
}

order = pd.DataFrame(orders)
"""
print(order)
# Use custom function to find average of each category

def find__average(x):
    return (x.sum()/x.count()).round(2)

avg = order.groupby("category")["revenue"].agg(find__average)
#print(avg)

best_category = order.groupby("category")["revenue"].max().sort_values(ascending=False).idxmax()
print(best_category)

print("------------------------------------------------------------------------------------")
# 1️⃣ Revenue per Category per Region
# Create a pivot table that shows:
# | Category | North Revenue | South Revenue |

pivot = pd.pivot_table( order,
                        values= "revenue",
                        index = "category",
                        columns= "region" ,
                        aggfunc=  "sum",
                        fill_value = 0                  

).rename(columns={"North":"North Revenue", "South":"South Revenue"})
print(pivot)
"""
print("------------------------------------------------------------------------------------")
# 2️⃣ Custom Discount Function
# Create a custom function:
# Rules:
# Revenue	Discount
# >1500	15%
# 1000–1500	10%
# <1000	5%
# Add a new column:
# discount_amount
# then create a pivot table showing:
# total discount per category

def discount__generator(r):
    if r > 1500:
        return r * 0.15
    elif r <= 1500 and r >=1000 :
        return r * 0.10
    elif r < 1000:
        return r * 0.05
    
order["discount"] = order["revenue"].apply(discount__generator)
print(order)

pivot = pd.pivot_table(order,
                       values = 'discount',
                       index = 'category',
                       aggfunc = 'sum'
                       )
print(pivot)

print("------------------------------------------------------------------------------------")
# 3️⃣ Average Order Value per Region
# Create a pivot table showing:
# average revenue per region
# Then write a custom function that labels region performance:
# Avg Revenue	Label
# >1000	High Value
# 500–1000	Medium
# <500	Low
# Add a column region_performance.

def region_performance (r):
     if r > 1000:
        return "High"
     elif r <= 1000 and r > 500:
         return "Medium"
     elif r < 500:
         return "Low"
order["Performance"] = order.groupby("region")["revenue"].mean().apply(region_performance)
pivot = pd.pivot_table(order,
                       values = "Performance",
                       columns = "region",
                       aggfunc = "mean"
                       )

print (order)
print(pivot)
print("------------------------------------------------------------------------------------")
# 4️⃣ Category Efficiency Score
# Create a custom function:
# efficiency = revenue / quantity
# Add a column:
# efficiency_score
# Now create a pivot table:
# index = category
# values = efficiency_score
# aggfunc = mean
# Find which category has highest efficiency.

def efficiency_score(revenue, quantity):
    efficiency = revenue / quantity
    return efficiency

order["efficiency_score"] = (order['revenue'],order['quantity'].apply(efficiency_score))
print(order)