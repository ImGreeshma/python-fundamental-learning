import pandas as pd
dt = pd.read_csv("Policy_Info.csv")

"""
# sort by asc
sorted_asc = dt.sort_values(by="Premium")
print(sorted_asc) 
# sort by desc
sorted_desc = dt.sort_values(by="Premium",ascending=False)
print(sorted_desc)
# sort by asc and print top 5 records
sorted = dt.sort_values(by="ClaimAmount",ascending=False).head(5)
print(sorted)

# sorting and filtering together
combined =  dt[(dt["Premium"] > 0) &  (dt["ClaimAmount"] > 0) & (dt["Status"] == "Active")] \
                .sort_values(by="Premium",ascending =False)
print(combined)
"""
# Sort by 2 columns
sort_mul_col = dt[(dt["ClaimAmount"] > 0) & (dt["Status"] == "Active")] \
                .sort_values(by=["ClaimAmount","Region"],ascending=[False,True]) \
                .head(3) \
                .drop_duplicates(subset="PolicyNo",keep="first")
print(sort_mul_col)

# ✅ Problem S1
# Find all Active policies and sort them by Premium (high → low).
# Expected output idea:
# Only Active records
# Highest premium first

print(dt[dt["Status"] == "Active"] \
      .sort_values(by="Premium",ascending=False))

# ✅ Problem S2
# Get only PolicyNo and ClaimAmount columns
# for records where ClaimAmount > 50,000, sorted by ClaimAmount ascending.

sub_table = dt[["PolicyNo","ClaimAmount"]]
print(sub_table[sub_table["ClaimAmount"] > 50000] \
      .sort_values(by="ClaimAmount"))

# ✅ Problem S3
# Find policies where:
# Status = “Closed”
# Premium > 0
# Display only:
# PolicyNo, Status, Premium     

sub_table = dt[["PolicyNo","Status","Premium"]]
print(sub_table[(sub_table["Status"] == "Closed") & (sub_table["Premium"] > 0)])    

# ✅ Problem S4
# Show top 5 highest ClaimAmount records (any status)

print(dt.sort_values(by="ClaimAmount",ascending=False).head(5))


# ✅ Problem M1
# Find records where:
# ClaimAmount > 0
# Status = “Active”
# Then:
# Sort by ClaimAmount descending
# Show top 3 records

print(dt[(dt["ClaimAmount"] > 0 ) & (dt["Status"] == "Active")] \
        .sort_values(by="ClaimAmount",ascending=False) \
        .head(3))


# ✅ Problem M2
# Find invalid records where:
# Status = “Active”
# Premium = 0
# Sort them by Region alphabetically (A → Z)

print(dt[(dt["Status"] == "Active") & (dt["Premium"] == 0)] \
      .sort_values(by="Region"))


# ✅ Problem M3
# Find records where:
# Status is NOT “Active”
# ClaimAmount > 100000
# Sort by:
# ClaimAmount descending

print(dt[(dt["Status"] != "Active") & (dt["ClaimAmount"] > 100000)]
      .sort_values(by="ClaimAmount",ascending=False))

# ✅ Problem M4
# From Active policies:
# Sort by ClaimAmount descending
# Then by Region ascending
# Show top 5 results

print(dt[(dt["Status"] == "Active")] \
      .sort_values(by=["ClaimAmount","Region"],ascending=[False,True]) \
      .head(5)
      )


# ✅ Problem H1 — High risk records
# Create a dataframe called highRisk where a record is high risk if ANY of these are true:
# Status = “Closed”
# OR Premium = 0
# OR ClaimAmount > 100000
# Then:
# Sort by ClaimAmount descending

highRisk = dt[(dt["Status"] == "Closed") | (dt["Premium"] == 0) | (dt["ClaimAmount"] > 100000)] \
            .sort_values(by="ClaimAmount",ascending=False)
print(highRisk)


# ✅ Problem H2 — Clean + filter + sort
# Steps:
# Remove duplicate PolicyNo records (keep first occurrence)
# From the cleaned data, take only Active policies
# Sort by Premium descending
# Show top 5 records

non_duplicate = dt.drop_duplicates(subset="PolicyNo",keep="first")
print(non_duplicate[(non_duplicate["Status"] == "Active")] \
      .sort_values(by="Premium",ascending=False) \
      .head(5)
    )

# ✅ Problem H3 — Mixed conditions
# Find records where:
# Premium > 0
# AND ClaimAmount > 0
# AND Status = “Active”
# Then:
# Sort first by ClaimAmount descending
# Then by Region ascending

print( dt[(dt["Premium"] > 0) & (dt["ClaimAmount"] > 0) & (dt["Status"] == "Active")] \
            .sort_values(by=["ClaimAmount","Region"],ascending=[False,True])
)

# ✅ Problem H4 — QA audit style
# Create two separate outputs:
# 1️⃣ invalid_policies
# Status = “Active”
# Premium = 0
# 2️⃣ invalid_claims
# ClaimAmount > 100000
# Status ≠ “Active”
# Sort both results by PolicyNo.

invalid_policies = dt[(dt["Status"] == "Active") & (dt["Premium"] == 0)] \
                    .sort_values(by="PolicyNo")
invalid_claims = dt[(dt["ClaimAmount"] > 100000) & (dt["Status"] != "Active")] \
                    .sort_values(by="PolicyNo")
print(invalid_policies)
print(invalid_claims)

