import pandas as pd
employee_data = {
    "Name": ["Rahul", "Priya", "Amit", "Neha", "Karan"],
    "Age": [25, 29, 35, 27, 31],
    "Salary": [30000, 45000, 60000, 40000, 55000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}
employee_dataframe=pd.DataFrame(employee_data)
print(employee_dataframe)
print("--------------------------------Select One column-------------------------------------------------")
print(employee_dataframe[["Name","Department"]])
print("--------------------------------Select specific column by index-------------------------------------------------")
print(employee_dataframe.iloc[2])
print("--------------------------------Select specific column by value-------------------------------------------------")
print(employee_dataframe.loc[2,"Department"])
print("--------------------------------STPI Data-------------------------------------------------")
stpi_employee_data = [
    ["Aman", 24, 30000],
    ["Neeraj", 27, 45000],
    ["Alok", 25, 40000]
]

stpi_data_frame=pd.DataFrame(
    stpi_employee_data,
    columns=["Name","Age","Salary"]
)
print(stpi_data_frame)
print("--------------------------------ISRO Data-------------------------------------------------")
data = [
    {"Name": "Aman", "Age": 24, "Salary": 30000},
    {"Name": "Neeraj", "Age": 27, "Salary": 45000},
    {"Name": "Alok", "Age": 25, "Salary": 40000}
]
df = pd.DataFrame(data)
print(df)
print("----------------Make Index and remove from normal column list and --------------------------")
print("----------------------and make normal column again -------------------------------------")
df = pd.DataFrame({
    "Employee_ID": [101, 102, 103],
    "Name": ["Aman", "Alok", "Neeraj"],
    "Salary": [30000, 40000, 45000]
})
df = df.set_index("Employee_ID")
print(df)
print(df.index)
print(df.columns)
df = df.reset_index()
print(df)
