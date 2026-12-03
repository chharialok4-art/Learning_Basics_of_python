import pandas as pd
employee_data = {
    "Name": ["Rahul", "Priya", "Amit", "Neha", "Karan"],
    "Age": [25, 29, 35, 27, 31],
    "Salary": [30000, 45000, 60000, 40000, 55000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}
print("----------------------------Add Column--------------------------------------------------------")
emp_dataframe=pd.DataFrame(employee_data)
emp_dataframe["Address"]=["Indore","Ujjain","Gwalior","Dholpur","Bijawar"]
print(emp_dataframe)
print("----------------------------Calculate Column--------------------------------------------------------")
emp_dataframe["Annuel Salary"]=emp_dataframe["Salary"]*12
print(emp_dataframe)
print("----------------------------Create Age Group--------------------------------------------------------")
emp_dataframe["Age group"]=emp_dataframe["Age"].map(lambda x: "young" if x<=29 else "Mature")
print(emp_dataframe)
print("----------------------------Give Bonus 2026----------------------------------------------")
emp_dataframe["Bonus"]=emp_dataframe["Annuel Salary"]*(0.1)
print(emp_dataframe)
print("----------------------------total salary 2026----------------------------------------------")
emp_dataframe["total Salary 2026"]=emp_dataframe["Annuel Salary"]+emp_dataframe["Bonus"]
print(emp_dataframe)
print("----------------------------rename----------------------------------------------")
emp_dataframe=emp_dataframe.rename(columns={"Salary":"Monthly Salary"})
print(emp_dataframe)
print("----------------------------Drop Column----------------------------------------------")
emp_dataframe=emp_dataframe.drop(columns=["Age group"])
print(emp_dataframe)
print("----------------------------Department Wise Salary Average----------------------------------------------")
department_salary = emp_dataframe.groupby("Department")["Monthly Salary"].mean()
print(department_salary)
print("----------------------------Advance Indexing----------------------------------------------")
result=emp_dataframe.loc[(emp_dataframe["Age"] >= 25)&
                         (emp_dataframe["Monthly Salary"]>40000),
                         ["Name","Age"]]
print(result)
print("----------------------------Advance Indexing NOT condition----------------------------------------------")
result = emp_dataframe.loc[ ~(emp_dataframe["Department"] == "IT")]
print(result)
print("-----------------1:4 means in row 1,2,3 select and 0:2 means in column 0 ,1 column selected------------------------------------------------------")
print(emp_dataframe.iloc[1:4, 0:2])
print("-----------------Last row and last column------------------------------------------------------")
print(emp_dataframe.iloc[-1, -1])
print("-----------------for rows [0,2,4] and for column [0,3]------------------------------------------------------")
print(emp_dataframe.iloc[[0, 2, 4],[0, 3]])
employees = pd.DataFrame({
    "Name": ["Aman", "Alok", "Neeraj", "Vivek", "Ankur"],
    "Age": [24, 25, 27, 29, 26],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [30000, 40000, 45000, 55000, 35000]  
})
s001=pd.Series([101,102,103,104,105])
employees["Indexed"]=s001
print(employees)
print("------------------------------------Query Code---------------------------------------------------------")
result = employees.query("Salary >= 40000")
print(result)
print("------------------------------More Query------------------------------------------------------------")
result = employees.query(
    "Department == 'HR' and Salary >= 35000"
)
print(result[["Name", "Salary"]])
print("--------------------------Give Name, Age, Salary who are in IT and HR and age >=25 --------------------------------------------------------")
print(employees.loc[employees["Department"].isin(["IT", "HR"])&
                    (employees["Age"]>=25),
                    ["Name","Age","Salary"]])
print("----------------------------sort employee whoes salary greater then 30000----------------------------------------------------")
print(employees.loc[employees["Salary"] > 30000].sort_values(by="Salary",ascending=False))
print("-----------------------------------Combine All logics--------------------------------------------")
result = employees.loc[
    employees["Department"].isin(["HR", "IT"]) &
    (employees["Salary"] > 30000) &
    (employees["Age"] < 28),
    ["Name", "Department", "Age", "Salary"]
].sort_values(
    by="Salary",
    ascending=False
)
print(result)
print("---------------------------Practices-------------------------------------------------")
result001=employees.loc[employees["Department"].isin(["HR","IT"])& 
                        (employees["Salary"]>=30000)&
                        (employees["Age"]>25),
                        ["Name","Age","Salary","Department"]]