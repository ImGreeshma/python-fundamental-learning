import pandas as pd
import sqlite3

students = {
    "ID" : [1, 2, 3, 4],
    "Name" : ['Ali' , 'Sara', 'John', 'Mary']
}

scores = {
    "ID" : [1, 2, 3, 5],
    "Mark" : [78, 92, 85, 67]
}

student = pd.DataFrame(students)
score = pd.DataFrame(scores)

conn = sqlite3.connect(":memory:")
student.to_sql("student", conn, index = False, if_exists = "replace")
score.to_sql("score", conn, index = False, if_exists = "replace")
query = "SELECT S.ID, S.Name, M.Mark from Student S LEFT JOIN Score M ON S.ID = M.ID"
sql_result = pd.read_sql(query, conn)
print(sql_result)

# # INNER JOIN
# inner = pd.merge (student, score, on= "ID", how= "inner")
# print(inner)

# # LEFT JOIN
# left = pd.merge (student, score, on= "ID", how= "left")
# print(left)

# # RIGHT JOIN
# right = pd.merge (student, score, on= "ID", how= "right")
# print(right)

# # OUTER JOIN
# outer = pd.merge (student, score, on= "ID", how= "outer")
# print(outer)


students["score"] = students["ID"].map(scores).fillna("No Score")
print (student)