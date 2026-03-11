import pandas as pd
import os

print(pd.__version__)

# create sample data
data = {
    "Name": ["Anu", "Bala", "Kiran"],
    "Score": [85, 92, 78]
}

# create DataFrame
df = pd.DataFrame(data)

# basic operations
print(df)
print("***********************************")
print(df["Name"]) # Prints only the values of the given column with index starting from 0
print("***********************************")
print(df[["Name"]]) # Pertain the table structure. Print Name as a table with one Column

print("***********************************")

with open("qa_test_data.csv", "r") as test_data:
    testData = pd.read_csv(test_data)
    print(testData.head()) # print first 5 rows
    print(testData.shape) # print the dimension
    print(testData.info())

print(os.getcwd()) # To get the location where the VS Code is running
testData = pd.read_csv("qa_test_data.csv")
print(testData.head()) # print first 5 rows
print(testData.shape) # print the dimension
print(testData.info())

# 1️⃣ Invalid Active policies with Premium = 0
# 2️⃣ Claims > 100000 but Status not Active
# 3️⃣ High-risk records (Closed OR Premium = 0 OR ClaimAmount > 100000)
# 4 Find duplicates of records using policy number

dt = pd.read_csv("Policy_Info.csv")
print("~~~~~~~~~~~~~~~~~~~Invalid Policies~~~~~~~~~~~~~~~~~~~~~")
invalidPolicies = dt[(dt["Status"]== "Active") & (dt["Premium"] == 0)]
print(invalidPolicies)
print("~~~~~~~~~~~~~~~~~~~Invalid Claims~~~~~~~~~~~~~~~~~~~~~")
InvalidClaims = dt[(dt["ClaimAmount"] > 100000) & (dt["Status"] != "Active")]
print(InvalidClaims)
print("~~~~~~~~~~~~~~~~~~~High Risk Records~~~~~~~~~~~~~~~~~~~~~")
highRiskRecords = dt[(dt["Status"] == "Closed") | (dt["Premium"] == 0)| (dt["ClaimAmount"]>100000)]
print(highRiskRecords)
print("~~~~~~~~~~~~~~~~~~~Duplicated Policies~~~~~~~~~~~~~~~~~~~~~")
duplicatedRecords = dt[dt.duplicated(subset=["PolicyNo"],keep=False)]
print(duplicatedRecords)