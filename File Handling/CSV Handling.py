# Create a csv file manually in local system
# Save below details in it
#--------------------------------------------------------------------------------------------
    # test_id,test_name,status,priority,execution_time
    # 1,Login Test,PASS,High,1.2
    # 2,Signup Test,FAIL,Medium,2.5
    # 3,Payment Test,FAIL,High,3.8
    # 4,Logout Test,PASS,Low,0.9
    # 5,Profile Update,PASS,Medium,1.7
#---------------------------------------------------------------------------------------------
# Read the csv file and print only test names if the file exists at the specified location
# Print total number of test cases present in the csv file
# Print total number of pass and fail test cases
# Print the test exceeds the accepted execution time
# write failed cases in a file
"""
import os
import csv
with open("C:\\Users\\grees\\OneDrive\\Desktop\\qa_test_data.csv","r") as file:  
    with open("C:\\Users\\grees\\OneDrive\\Desktop\\failed_tests.csv","w") as fail_tc_report:
        if(os.path.exists("C:\\Users\\grees\\OneDrive\\Desktop\\qa_test_data.csv")):  # file exist check happened after opening it 
            reader = csv.reader(file)
            header = next(reader)
            rows = list(reader)
          
def total_test_cases(rows):
    test_case_count = 0
    for row in rows:
        test_case_count += 1
    print(f"Total Test Cases:", test_case_count)  # len(rows) can also be used
            
def pass_fail_count(rows):
    pass_count = 0
    fail_count = 0
    for row in rows:
        if row[2].upper() == "PASS":
            pass_count += 1
        elif row[2].upper() == "FAIL":
            fail_count += 1
    print(f"PASS:", pass_count)
    print(f"FAIL:", fail_count)

def check_execution_time(rows):
    tests_execeed_execution_time =[]
    for row in rows:
        if float(row[4]) > 2.0:
            tests_execeed_execution_time.append(row[1])
    print("Tests exceeding execution time of 2.0 seconds:")
    for test in tests_execeed_execution_time:
        print(test)

def write_failed_tests(rows):
    writer = csv.writer(fail_tc_report)
    for row in rows:
        if row[2].upper() == "FAIL":
            writer.writerow (row[1])   


total_test_cases(rows)
pass_fail_count(rows)
check_execution_time(rows)
write_failed_tests(rows)


print("******************************************************************************")

# Read the csv file and print only test names if the file exists at the specified location
# Print total number of test cases present in the csv file
# Print total number of pass and fail test cases
# Print the test exceeds the accepted execution time
# write failed cases in a file
# Priority-wise FAIL count
# Test case health summary
"""
# Alternative and Improved method
# ************BEST PRACTICES******************
# Avoid global variables like rows
# Open files only where needed
# Use constants for file paths
import os
import csv

FILE_PATH = "C:\\Users\\grees\\OneDrive\\Desktop\\test_data.csv"
FAILED_TC_PATH = "C:\\Users\\grees\\OneDrive\\Desktop\\failed_tests.csv"
SUMMARY_REPORT = "C:\\Users\\grees\\OneDrive\\Desktop\\test_summary.csv"

def read_csv():
    if not os.path.exists(FILE_PATH):
        print("CSV file does not exist")
        return []

    with open(FILE_PATH, "r") as file:
        reader = csv.reader(file)
        next(reader)  # skip header
        return list(reader)

def totalTestCases(rows):
    print("Total Test Cases:", len(rows))
    return len(rows)

def passFailCount(rows):
    pass_count = 0
    fail_count = 0

    for row in rows:
        if row[2].upper() == "PASS":
            pass_count += 1
        elif row[2].upper() == "FAIL":
            fail_count += 1
    return pass_count, fail_count

def checkExecutionTime(rows):
    print("Tests exceeding execution time of 2.0 seconds:")
    for row in rows:
        if float(row[4]) > 2.0:
            print(row[1])

def writeFailedTests(rows):
    with open(FAILED_TC_PATH, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["test_id", "test_name"])

        for row in rows:
            if row[2].upper() == "FAIL":
                writer.writerow([row[0],row[1]])

def failCountByPriority(rows):
    priority = {
        "Low" : 0 ,
        "Medium" : 0,
        "High" : 0,
        "Critical" : 0
    }
    for row in rows:
        if row[2].upper() == "FAIL":
            priority[row[3]] += 1
            
    for key, value in priority.items():
        if value > 0:
            print(f"{key} : {value}")

def testSummaryReport(tot, passTC, failTC, rows):
    totalExecutionTime = 0.0
    print ("Total Test Cases :", tot)
    print ("Pass Percentage :" , int(passTC/tot*100),"%")
    print ("Fail Percentage :", int(failTC/tot*100),"%")
    for row in rows:
        totalExecutionTime += float(row[4])
    print ("Average Execution Time :", totalExecutionTime/tot , "seconds")
    
#def passPercentPerPriority (rows):
    # high_pass = high = medium_pass = medium = low_pass = low = 0
    # for row in rows:
    #     if row[3].upper() == "HIGH":
    #         high += 1
    #         if row[2].upper() == "PASS":
    #             high_pass += 1        
    #     elif row[3].upper() == "MEDIUM":
    #         medium += 1
    #         if row[2].upper() == "PASS":
    #             medium_pass += 1    
    #     elif row[3].upper() == "LOW":
    #         low += 1 
    #         if row[2].upper() == "PASS":
    #             low_pass += 1               
    # print(f"High -> {high_pass/high*100}%")
    # print(f"Medium -> {medium_pass/medium*100}%")
    # print(f"Low -> {low_pass/low*100}%")
    #---------------------Optimized Way---------------------------------------
def passPercentPerPriority (rows):
    priority = {} 
    passed = {}
    for row in rows:
        prior = row[3].upper()
        status = row[2].upper()
        priority[prior] = priority.get(prior,0)+1

        if status == "PASS":
            passed[prior] = passed.get(prior,0)+1

    for key in priority.keys():
        percent = passed[key]/priority[key]*100
        print(f"{key}:{percent}%")
print ("******************************************************************")    
def slowestTest(rows):
    slowestTest ={}
    for row in rows:
        slowestTest[row[1]] = float(row[4])
    
    slowestTestCase = max(slowestTest, key=slowestTest.get)
    slowestExecutionTime = slowestTest [slowestTestCase]
    print(f"Test Name is {slowestTestCase} \nExecution Time is{slowestExecutionTime} seconds")


def priorityWiseStatusReport (rows):
    with open (SUMMARY_REPORT,"w", newline="") as summary:
        priority = {}
        failed_tc = {}
        for row in rows:
            p = row[3].upper()
            status = row[2].upper()

            priority[p] = priority.get(p,0) + 1
            if status == "FAIL":
                failed_tc[p] = failed_tc.get(p,0) + 1

        for p in priority:
            failed_tc[p] = failed_tc.get(p, 0)
        writer = csv.writer(summary)
        writer.writerow(["priority", "total_test","failed_test"])

        for key in priority.keys():
                writer.writerow([key,priority[key],failed_tc[key]])


# MAIN FLOW
rows = read_csv()

totalTest = totalTestCases(rows)
passCount, failCount = passFailCount(rows)
checkExecutionTime(rows)
writeFailedTests(rows)
failCountByPriority(rows)
testSummaryReport (totalTest, passCount, failCount, rows)
passPercentPerPriority(rows)
slowestTest(rows)
priorityWiseStatusReport(rows)

print("***********************************************************************************")