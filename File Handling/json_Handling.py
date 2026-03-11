import json
"""data = {
    "name": "Greeshma",
    "role": "QA",
    "experience": 6,
    "policy": {
        "policyNumber": "P1001",
        "status": "Active",
        "premium": 50000
    },
    "skills": ["Manual Testing", "API Testing", "UX Design"],
    "employees": [
        {"name": "Asha", "role": "QA"},
        {"name": "Rahul", "role": "Developer"},
        {"name": "Meena", "role": "QA"}
    ],
    "response" : {
        "claimNumber": "C1001",
        "status": "Approved",
        "amount": 25000
    },
    "transactions": [
    {"id": 1, "amount": 5000},
    {"id": 2, "amount": 15000},
    {"id": 3, "amount": 25000}
    ]
}
print(data["role"])
print(data["policy"]["premium"])
print(data["skills"][1])

for key in data["employees"]:
    if (key["role"] == "QA"):
        print(key["name"])

if(data["response"]["status"].lower() == "approved" and data["response"]["amount"] > 20000):
    print("Test Passed")

amount = 0
for trans in data["transactions"]:
    amount += trans["amount"]
print(f"Total Transaction Amount is {amount}")
my_transaction = {
    "transactions": [
        {"id": 1, "amount": 5000},
        {"id": 2, "amount": 15000},
        {"id": 3, "amount": 25000}
    ]
}
with open ("transaction.json" , "w") as file:
    json.dump(my_transaction, file, indent = 4)
"""
claim = {
    "claims": [
        {"id": "C101", "status": "Approved", "amount": 20000},
        {"id": "C102", "status": "Pending", "amount": 15000},
        {"id": "C103", "status": "Approved", "amount": 30000}
    ]
}
with open ("claims.json", "w") as file:
    json.dump(claim, file, indent = 2)
with open ("claims.json", "r") as file:
    claim_data = json.load(file)
    # Print only Approved claim IDs
    # Print total Approved claim amount
    approved_claim_amount = 0
    for claim in claim_data["claims"]:
        if claim["status"].lower() == "approved":
            print(claim["id"])
            approved_claim_amount += claim["amount"]
    print(approved_claim_amount)

# Update JSON Data
# 👉 Change status of claim "C102" to "Rejected"
# 👉 Write updated data to new file called updated_claims.json
with open ("claims.json", "r") as file:
    claim_data = json.load(file)

for claim in claim_data["claims"]:
    if claim["id"] == "C102":
        claim["status"] = "Rejected"
    
with open ("updated_claims.json", "w") as updated_file:
    json.dump(claim_data, updated_file, indent= 4)


# Add New Entry
# Add a new claim: {"id": "C104", "status": "Approved", "amount": 50000}
# Append it to claims list and save back to file.
new_claim = {"id": "C104", "status": "Approved", "amount": 50000}
with open ("claims.json", "r") as file:
    claim_data = json.load(file)
claim_data["claims"].append(new_claim)

with open ("claims.json", "w") as file:
    json.dump(claim_data, file, indent= 4)
    print ("File updated")