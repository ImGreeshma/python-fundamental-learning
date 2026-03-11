import pandas as pd
import os
print(os.getcwd())
dt = pd.read_csv("Policy_Info.csv")

"""
policy_by_status = dt.groupby("Status")["PolicyNo"].count()
print(policy_by_status)

total_claim_by_status = dt.groupby("Status")["ClaimAmount"].sum()
print(total_claim_by_status)

avg_premium_by_region = dt.groupby("Region")["Premium"].mean()
print(avg_premium_by_region)


summary = dt.groupby("Status").agg({
    "Premium": "mean",
    "ClaimAmount": "sum",
    "PolicyNo": "count"
})
print(summary)

# ✅ Problem G1
# Find number of policies per Region.

print(dt.groupby("Region")["PolicyNo"].count())

# ✅ Problem G2
# Find total Premium per Status.
print(dt.groupby("Status")["Premium"].sum())

# ✅ Problem G3
# Find average ClaimAmount per Status.
print(dt.groupby("Status")["ClaimAmount"].mean())

# ✅ Problem G4
# Find maximum ClaimAmount in each Region.
print(dt.groupby("Region")["ClaimAmount"].max())


# ✅ Problem G5
# From Active policies only, find:
# Total ClaimAmount per Region
active_policies = dt[(dt["Status"] == "Active")]
print(active_policies.groupby("Region")["ClaimAmount"].sum())

# ✅ Problem G6
# For each Status, find:
# Total Premium
# Total ClaimAmount
# Number of policies
# (One single GroupBy table)

print(dt.groupby("Status").agg(
    {
        "Premium":"sum",
        "ClaimAmount": "sum",
        "PolicyNo" : "count"
    }
))

# ✅ Problem G7
# Find average Premium per Region,
# then sort regions from highest average to lowest.

print(dt.groupby("Region")["Premium"].mean().sort_values(ascending=False))


# ✅ Problem G8
# Find count of policies per Status,
# then sort from highest count to lowest.
print(dt.groupby("Status")["PolicyNo"].count().sort_values(ascending=False))

# AG1 — Risk by Status (sorted report)
# For each Status, show:
# Average Premium
# Total ClaimAmount
# Policy count
# Then sort the table by Total ClaimAmount (high → low).
# Expected idea (structure):
# Status	Avg Premium	Total Claim	Policy Count

risk_by_status = dt.groupby("Status").agg(
{
    "Premium": "mean",
    "ClaimAmount" : "sum",
    "PolicyNo" : "count"
})
print(risk_by_status.sort_values("ClaimAmount",ascending=False))


# AG2 — Region dashboard for Active policies
# From Active policies only, create a table per Region showing:
# Average Premium
# Total ClaimAmount
# Number of policies
# Then sort the table by Total ClaimAmount descending

region_dashboard = dt[dt["Status"]=="Active"].groupby("Region").agg(
    {
        "Premium" : "mean",
        "ClaimAmount" : "sum",
        "PolicyNo" : "count"
    }
) \
.sort_values(by="ClaimAmount",ascending=False)
print(region_dashboard)

# AG3 — Claim exposure only for valid policies
# Consider “valid policies” as:
# Premium > 0
# ClaimAmount > 0
# From these records, find:
# Total ClaimAmount per Status, sorted high → low.
print(dt[(dt["Premium"] > 0 ) & (dt["ClaimAmount"] > 0)] \
.groupby("Status")["ClaimAmount"].sum() \
.sort_values(ascending=False))


# AG4 — Duplicate-safe region report
# Steps:
# Remove duplicate PolicyNo (keep first)
# From the cleaned data, keep only Active policies
# Find total ClaimAmount per Region
cleaned_data = dt.drop_duplicates(subset="PolicyNo",keep="first") 
print(cleaned_data[cleaned_data["Status"] == "Active"].groupby("Region")["ClaimAmount"].sum())


# AG5 - For each Region, find the PolicyNo with the highest ClaimAmount

print(dt.loc[dt.groupby("Region")["ClaimAmount"].idxmax()]) # this retrieves entire row
print(dt.loc[dt.groupby("Region")["ClaimAmount"].idxmax(),["PolicyNo","Region"]]) # retrieves required columns


# 🔹 AG6 — Multi-condition + GroupBy
# From policies where:
# Status = “Active”
# AND ClaimAmount > 50,000
# Find:
# Total Premium per Region
# Sorted from highest to lowest.

print(dt[(dt["Status"] == "Active") & (dt["ClaimAmount"] > 50000) ] \
.groupby("Region")["Premium"].sum().sort_values(ascending= False))

"""
# 🔹 AG7 — Business-style KPI table
# Create one single table per Region showing:
# Total Premium
# Total ClaimAmount
# Average ClaimAmount
# Policy count
# Then sort by Policy count descending

print(dt.groupby("Region").agg(
{
    "Premium":"sum",
    "ClaimAmount":"sum",
    "ClaimAmount":"mean",
    "PolicyNo":"count"

}).sort_values(by="PolicyNo",ascending=False))


print(dt.groupby('Region').agg(
    {
        "Premium": ["sum", "mean", "count"],
        "PolicyNo": "count"
    }
))


print(dt.groupby(["Premium","ClaimAmount"])["PolicyNo"].count())