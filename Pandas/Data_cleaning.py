import pandas as pd

data  = {
    "Name" : ['Abi', 'Bala' ,'Greeshma', None, 'Varsha', 'Manu', 'Velu','Greeshma'],
    "Score" : [80.9 , 88.7 , 95.4 , 49.8 , None, 77.8 , None, 95.4],
    "Grade" : ['B', 'B', 'A', 'F', 'A', 'C', 'B', 'A'],
    "Age" : [32, 33, 29, 28, 30, 35, None, 29]
}

df = pd.DataFrame(data)
# print (df)
print(df.notnull())
"""
# To check the values null
print(df.isnull()) 

# To find the % of null for each column 
print((df.isnull().sum() / len(df)*100).round(1))


print(df[df.isnull().any(axis = 1)]) # To print all rows which has atleast one null 
print(df[df.isnull().all(axis = 1)]) # To print all rows which has all the values NULL 


print(df[df.notnull().any(axis =1)]) # print rows if any of the value is not null
print(df[df.notnull().all(axis =1)]) # print rows if all the values are not null

# Drop the NULL values
df_dropped = df.dropna()
print(df_dropped)
print(f"Remaining Rows: {len(df_dropped)} out of {len(df)}")

# Drop rows only if Score is NONE
df_scorena = df.dropna(subset = ["Score"])
print(df_scorena)

# Drop an entire column
df_no_age = df.drop(columns=["Age"])
print(df_no_age)


# Fill null values
# Techniques to fill the NULL values
    
# 1. Replace with a fixed value
df_copy = df.copy()
df_copy["Name"] = df_copy["Name"].fillna("Name Not Found")
print(df_copy)

# 2.1 Replace with mean 
score__mean = df_copy["Score"].mean().round(2)
print(f"Score Mean : {score__mean}")
df_copy["Score"] = df_copy["Score"].fillna(score__mean)
print(df_copy)

# 2.1 Replace with median
age_median = df_copy["Age"].median()
print(age_median)
df_copy["Age"] = df_copy["Age"].fillna(age_median) 
print(df_copy)

# Find and Handle Duplicates

print(df.duplicated())
print(df[df.duplicated()])
print(df.duplicated().sum())

# Drop the duplicates
df_no_dupe = df.drop_duplicates()
print(len(df))
print(len(df_no_dupe))
print (df_no_dupe)

# Keep the last occurance and drop first occurance
keep_last = df.drop_duplicates(keep = "last")
print(keep_last)

# Drop all the occurances (Original and all duplicates)
drop_all_occurance = df.drop_duplicates(keep = False)
print(len(drop_all_occurance))
print(drop_all_occurance)

name_no_dupe = df.drop_duplicates(subset = "Name", keep="first")
print(name_no_dupe)
"""


# Categorical Vs Numerical

# To change numerical values into categorical
df_copy = df.copy()
print(df_copy.dtypes)

df_copy["Age"] =df_copy["Age"].astype('category')
print(df_copy.dtypes)

# After set a column as category, without set the categories, we cant fill it to None
# Set a Category
df_copy["Age"] = df_copy["Age"].cat.add_categories("Unknown")

# Fill None to Unknown
df_copy["Age"] = df_copy["Age"].fillna("Unknown")
print(df_copy)

print(df_copy["Age"].value_counts())

# To change categorical values into numerical
print(df_copy.dtypes) # age is categorical
df_copy["Age"] = pd.to_numeric(df_copy["Age"], errors= 'coerce')

print(df_copy.dtypes)

# convert string to numeric
# df_copy["Name"] = pd.to_numeric(df_copy['Name'])  # It will throw parse error as string cant be converted into numeric

# df["Name"] = pd.to_numeric(df['Name'], errors= 'raise') # It will throw parse error as string cant be converted into numeric

df_copy["Name"] = pd.to_numeric(df_copy['Name'], errors= 'coerce') # Instead of error, it will assign NaN to the column Name
print(df_copy)


# Real world use case

def null_report(df):
    total_rows = len(df)
    null_count = df.isnull().sum()
    null_percent = (null_count / total_rows * 100 ).round(1)

    print("~~~~~~~~~~~~~~~~~~~~~~NULL REPORT~~~~~~~~~~~~~~~~~~~~~~")
    print(f"Total Rows: {total_rows}\n")
    print(f"Total Columns: {len(df.columns)}")

    for col in df.columns:
        count = null_count[col]
        pct = null_percent[col]
        status = "Clean" if count == 0 else f"{count} missing ({pct}%)"
        print(f"{col:<10} {status}")
null_report(df)