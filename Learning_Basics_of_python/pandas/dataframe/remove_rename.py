import pandas as pd
employee = pd.DataFrame({
    "Name": ["Aman", "Alok", "Neeraj", "Vivek", "Ankur"],
    "Age": [24, 25, 27, 29, 26],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [30000, 40000, 45000, 55000, 35000],
    "Bonus": [3000, 4000, 4500, 5500, 3500]
})
employee.drop(["Bonus"], inplace=True,axis=1)
print(employee)
print("---------------------------------Replace Character----------------------------------------------")
employee.columns=(employee.columns.str.lower().str.replace(" ","_"))
print(employee)
print("-------------------------------Move Salary to first place-----------------------------------------------------")
cols = ["salary"] + [col for col in employee.columns if col != "salary"]
employee=employee[cols]
print(employee)
print("-------------------------------ReIndexing-----------------------------------------------------")
employee = employee.reindex(
    columns=["salary", "name", "department", "age", "bonus"]
)
print(employee)
employee["bonus"]=employee["salary"]*0.10
print("-------------------------------remove column by position using insert----------------------------------------------------")
salary = employee.pop("salary")
employee.insert(1, "salary", salary)
print(employee)
print("-------------------Change Department values using  Replace----------------------------------------")
employee["department"]=employee["department"].replace({"IT":"Information Technology"})
print(employee)