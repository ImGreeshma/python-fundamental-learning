import pandas as pd
""""
score = pd.Series([99, 80, 54, 98, 75])
print(score)
grade = pd.Series(['A', 'A', 'C', 'B', 'A'], index = ["Greeshma", "Manu", "Nila", "Usha", "Varsha"])
print(grade)


# improper data
student_data = {
    "Name" : ["Greeshma", "Manu", "Nila", "Usha", "Varsha"],
    "Grade" : ['A', 'A', 'C', 'B','A'],
    "Score" : [100, 89, 98, 88, 94]
}

df = pd.DataFrame(student_data)
print (student_data)
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.head()) # first 5 records
print(df.head(2))
print(df.tail()) # last 5 records
print(df.tail(2))
print(df.info())
print(df.describe()) # provides statistical summary of neumerical columns of the data frame
print(df["Score"]) # returns Series
print(df[["Score"]]) # returns Dataframe

with open("pipe_delimiter.txt" , "r") as file:
    pipe_delimiter_data = pd.read_csv(file, sep = "|")
    print (pipe_delimiter_data)

"""
employee = {
    "emp_id" : [1041, 1042, 1043],
    "name" : ["Abi","Greeshma", "Cheenu"],
    "department" : ["IT","QA", "Support"],
    "Salary": ["35000","40000","25000"]
}

employee_df = pd.DataFrame(employee)
# print(employee_df[employee_df["emp_id"]== 1042] )
# print(employee_df.loc[employee_df["emp_id"]==1042])
print (employee_df.query('emp_id == 1042'))