# Print names with more than 4 characters
name = ["Alice", "Bob", "Charlie","David","Eva","Frank","Grace","Hannah","Ian","Jack"]
mark = [25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90, 95, 100]
for i in range(len(name)):
    if(len(name[i])>4):
        print(name[i])

for index in range(len(mark)):
    if(mark[index]>=50):
        print("passed: " + str(mark[index]))

results = ["PASS", "FAIL", "PASS", "PASS", "FAIL", "PASS"]
pass_count = 0
for result in results:
    if result == "PASS":
        pass_count += 1
print("Number of PASS results: " + str(pass_count))

statuses = ["PASS", "FAIL", "PASS", "PASS"]
count =0 
for counter in statuses :
	if (counter == "PASS"):	
		count+=1
print(count)

codes = [200, 200, 500, 404]
pass_status = False
for status in codes:
	if(status==200):
		pass_status = True
		break
if(pass_status == False):
	print("API Failed")


times = [120, 90, 200, 110]
for time in times:
	if(time>100):
		print(time)	

bugs = ["Bug1", "Bug2", "Bug3"]
bugs.append("Bug4")
bugs.insert(1,"Bug1.1")
print(bugs)

statuses = ["PASS", "FAIL", "PASS", "FAIL"]
statuses.remove("FAIL")
statuses.pop(2)
print(statuses)

times = [120, 90, 200, 110]
times.sort()
print(times[3])
if(times[-1]>150):  # Check if the highest response time is greater than 150
    print("High response time")
    
scores = [85, 92, 78, 95, 88, 73, 90]
high_score = []
for score in scores:
		high_score.append(score > 85) 
print (high_score)