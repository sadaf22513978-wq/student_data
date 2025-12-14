import pandas as pd
import sqlite3
file_path = "project_1.xlsx"
data = pd.read_excel(file_path)
data = data.dropna()
# data["Result"]= data["marks"].apply(lambda x: "pass" if x>=50 else "fail")
# def grade(marks):
#     if marks >=85:
#         return "a"
#     elif marks >=70:
#         return "b"
#     elif marks >=50:
#         return "c"
#     else:
#         return "d"
# data["Grade"] = data["marks"].apply(grade)
conn=sqlite3.connect("mydatabase.db")
data.to_sql("ppp",conn, if_exists="replace",index=False)
print("data successully transfered to sql database!")
conn.close()