"""
for i in range(1,6):
    print(i)  
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
for i in range (1,10):
	if(i%2==0):
		print(i)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
i=1
while i<=5:
	print (i)
	i+=1
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
i=10
while i >=1:
	print (i)
	i-=1
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

statuses = ["PASS", "PASS", "FAIL", "PASS"]
for status in statuses:
	if (status == "FAIL"):
		print("TEST FAILED")
		break
	else :
		continue
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
times = [120, 95, 180, 90]
times.sort()
print(times)
if(times[-1] > 150):
    print("SLOW API")
	
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

for i in range (1,10):
	if (i ==3):
		continue
	elif (i==7):
		break
	print(i)
	
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

i = 1
while i<=5:
	if(i==2):
		i+=1
		continue
        
	else:
		print(i) 
		i+=1
	
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

results = ["PASS", "PASS", "PASS", "FAIL", "PASS"]
for result in results:
    if(result == "FAIL"):
        print("FIRST FAILURE FOUND")
        break   

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
responses = [200, 200, 500, 500, 200]
for i in range(len(responses)-1):
	if (responses[i] == 500 and responses[i+1] == 500):
		print ("SERVER UNSTABLE")
            
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

names = ["Anna", "", "Bob", "", "Cathy"]
for i in range(len(names)):
	if(names[i] == ""):
		continue
	else:
		print(names[i])
		
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
times = [120, 90, 200, 110, 180]
count =0
for time in times:
	if (time > 150):
		count+=1
if(count>2):
	print("More than 2 slow APIs")
	
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
steps = ["Login", "Search", "Pay", "Logout"]
for step in steps:
	if (step == "Pay"):
		break
	else:
		print(step)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

for i in range (1,6):
	k=1
	while (k<=i):
		print("*", end ="")
		k+=1
	print("\n")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
"""
csv_results = ["PASS", "PASS", "FAIL", "PASS"]
api_results = ["PASS", "PASS", "PASS", "PASS"]
for i in range(len(csv_results)):
    if (csv_results[i] !=  api_results[i] ):
        print("Mismatch at index ",i,": CSV=",csv_results[i]," API=",api_results[i])