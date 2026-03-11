"""
with open("C:\\Users\\grees\\OneDrive\\Desktop\\qa_logs.txt","r") as file:
    content = file.read()
    print(content)
print("--------------------------------------------------")
import datetime
now = datetime.datetime.now()
with open("C:\\Users\\grees\\OneDrive\\Desktop\\qa_logs.txt","r") as file:
    fail_count = 0
    for line in file:
        if "FAIL" in line:
            fail_count += 1
print(f"Total FAIL count:", fail_count)
with open("C:\\Users\\grees\\OneDrive\\Desktop\\qa_reports.txt","w") as report:
    report.write(f"Total FAIL count: {fail_count}")
    report.write(f"\nReport generated on: {str(now)}")
print("--------------------------------------------------")

# Count total lines
# Find failed test names
# write failed test names to a new file with serial numbers
# Stop after writing 2 failed test names
# Add report generation date and time at the end of each line

import datetime
now = datetime.datetime.now()
with open("C:\\Users\\grees\\OneDrive\\Desktop\\qa_logs.txt","r") as file:
    with open("C:\\Users\\grees\\OneDrive\\Desktop\\failed_tests.txt","w") as error_tests:
        line_count = 0
        s_no = 1
        for line in file:
            line_count += 1
            if "FAIL" in line or "Fail" in line or "fail" in line:
                print(line.split(" - ")[0])
                error_tests.write(str(s_no) +". "+line.split(" - ")[0] + " --- Report Generated on "+ str(now)+"\n")
                s_no += 1
                if s_no > 2:
                    break
print(f"Total line count:", line_count)
"""

