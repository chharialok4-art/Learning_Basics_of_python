import pandas as pd
import numpy as np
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
    "Name": ["Aman", "Alok", "Neeraj", "Vivek", "Ankur","Anmol"],
    "Age": [24, 25, 27, 29, 26, 34],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Railways"],
    "Salary": [30000, 40000, np.nan, 55000, 35000, np.nan]  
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
print("--------------------------Department in accending order and Salary in decending order-----------------------------------------------------------")
print(employees.sort_values(by=["Department", "Salary"],ascending=[True, False]))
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
print("--------------------------------------More Efficient Way then Apply function------------------------------------------------------")
employees.loc[employees["Department"] == "HR","Salary"] *= 1.15
print("-----------------------------Where------------------------------------------------------")
employees["Status"] = np.where(
    employees["Salary"] >= 45000,
    "Eligible",
    "Not Eligible"
)
print("-----------------------------replace nan by mean------------------------------------------------------")
employees["Salary"]=employees["Salary"].fillna(employees["Salary"].mean())
print(employees)
employee_taskcraft = pd.DataFrame({
    "Name": ["Sunam", "Arjun", "Zeeshan", "Vivek", "Mohit"],
    "Age": [24, np.nan, 27, 29, np.nan],
    "Department": ["IT", "HR", "IT", np.nan, "HR"],
    "Salary": [30000, 40000, np.nan, 55000, 35000]
})
print("----------------------------New Dataset-------------------------------------------------------")
print(employee_taskcraft)
print("-------------------------------Count numbers of nun value in column----------------------------------------------------")
print(employee_taskcraft.isna().sum())
print("-------------------------------fill the nun age with mean of age----------------------------------------------------")
employee_taskcraft["Age"]=employee_taskcraft["Age"].fillna(employee_taskcraft["Age"].mean())
print(employee_taskcraft)
print("-----------------------------Keep last occurence---------------------------------------------------")
employee_duplicates = pd.DataFrame({
    "Name": ["Sunam", "Arjun", "Sunam", "Zeeshan"],
    "Department": ["IT", "HR", "Finance", "IT"],
    "Salary": [30000, 40000, 35000, 45000]
})
employee_duplicates.drop_duplicates(
    subset=["Name"],
    keep="last",
    inplace=True
)
print(employee_duplicates)
print("--------------------------------employee_taskcraft loc[0:2]---------------------------------------------------")
print(employee_taskcraft.loc[0:2])
print("--------------------------------employee_taskcraft[0:2]---------------------------------------------------")
print(employee_taskcraft[0:2])
print("--------------------------------employee_taskcraft[0:2,[Name,Salary]]---------------------------------------------------")
print(employee_taskcraft.loc[0:2,["Name","Salary"]])
print("--------------------------------employee_taskcraft.loc[[0,2,4,],[Name,Salary]]---------------------------------------------------")
selected_employees=employee_taskcraft.loc[[0,2,4],["Name","Salary"]]
print(selected_employees)
print("-------------------------select employee whoes salary > 40000-----------------------------------------")
print(employee_taskcraft.loc[employee_taskcraft["Salary"] > 40000,["Name", "Salary"]])
print("---------------------------Department=IT & Salary>20000--------------------------------------------")
print(employee_taskcraft.loc[(employee_taskcraft["Department"]=="IT")&(employee_taskcraft["Salary"]>20000),["Name","Department","Salary"]])
print("----------------------------------------------------------------------------------------------")
print(employee_taskcraft[(employee_taskcraft["Department"]=="IT")&(employee_taskcraft["Salary"]>20000)])
print("----------------employee_taskcraft.iloc[0,1]---------means 1st row 2nd column--------------------------------------------")
print(employee_taskcraft.iloc[0,1])
print("----------------employee_taskcraft.iloc[0:3]---------means 0th,1st,2nd row--------------------------------------------")
print(employee_taskcraft.iloc[0:3])
print("-----------------------0th,2nd,4th row and 0th,3rd column----------------------------------------------")
print(employee_taskcraft.iloc[[0,2,4],[0,3]])
print("-------------------------------------conditional Flitering--------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Age"]>25])
print("-------------------------------------Not conditional Flitering --------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Department"]!="IT"])
print("-------------------------------------notna() --------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Salary"].notna()])
print("---------------------------------multiple notna----------------------------------------")
print(employee_taskcraft[employee_taskcraft["Age"].notna() & employee_taskcraft["Salary"].notna()])
print("-------------------------------------isna() --------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Age"].isna()])
print("------------------------------------Negation condition--------------------------------------------")
print(employee_taskcraft[~(employee_taskcraft["Department"] == "IT")])
print("------------------------------------isin--------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Department"].isin(["IT","HR"])])
print("----------------------between [include both endpoints]-------------------------------")
print(employee_taskcraft[employee_taskcraft["Salary"].between(30000,40000)])
print("--------------------------------isin ,between together-----------------------------------------")
print(employee_taskcraft[employee_taskcraft["Department"].isin(["IT","HR"]) & employee_taskcraft["Age"].between(24,27)])
print("---------------------------------between with loc[]------------------------------------------------------------")
print(employee_taskcraft.loc[
    employee_taskcraft["Salary"].between(30000, 40000, inclusive="both"),
    ["Name", "Salary"]
])
print("---------------------------------between without loc[]------------------------------------------------------------")
print(employee_taskcraft[
    employee_taskcraft["Department"].isin(["IT", "HR"]) &
    employee_taskcraft["Salary"].between(30000, 40000)
])
print("---------------------------------filter------------------------------------------------------------")
print(employee_taskcraft.filter(
    items=["Name", "Age", "Salary"]
))
print("---------------------------------filter- with like-----------------------------------------------------------")
print(employee_taskcraft.filter(like="a"))
print("---------------------------------column selection-----------------------------------------------------------")
mask = employee_taskcraft.columns.str.endswith("y")
result = employee_taskcraft.loc[:, mask]
print(result)
print("----------------------------------change department nan to senior---------------------------------------")
mask = (
    (employee_taskcraft["Age"] > 25) &
    (employee_taskcraft["Salary"].notna())
)
employee_taskcraft.loc[mask, "Department"] = "Senior"
result = employee_taskcraft.loc[
    :,
    ["Name", "Department", "Salary"]
]
print(result)
print("------------------------------------where multiple condition-----------------------------------------------")
conditions = [
    employee_taskcraft["Age"].isna(),
    employee_taskcraft["Age"] >= 28
]
choices = [
    "Unknown",
    "Senior"
]
employee_taskcraft["Experience_Level"] = np.select(
    conditions,
    choices,
    default="Junior"
)
print(employee_taskcraft)
print("-----------------------------------rank-------------------------------------------------")
employee_taskcraft["Salary_rank"]=employee_taskcraft["Salary"].rank(ascending=False,method="min")
print(employee_taskcraft)
print("----------------------------------Apply----------------------------------------------")
employee_taskcraft["Salary_Category"]=employee_taskcraft["Salary"].apply(lambda x: "High" if x >= 50000 else "Medium" if x >= 35000 else "Low")
print("------------------------------------groupby with transform----------------------------------------------")
employee_taskcraft["Department_Avg_Salary"]=(employee_taskcraft.groupby("Department")["Salary"].transform("mean"))
print("----------------------------statistic Analysis using groupby-----------------------------------------------------")
department_summary = employee_taskcraft.groupby("Department")["Salary"].agg(["mean", "max", "min"])
print(department_summary)
print("-------------groupby with statistical analysis by giving column name----------------------------")
department_summary=employee_taskcraft.groupby("Department").agg(Average_Salary=("Salary", "mean"),
                                                                 Maximum_Age=("Age", "max"),
                                                                Minmun_Age=("Age","min"),
                                                                Number_Employee=("Name","count"))
print(department_summary)
print("---------------------------------nlargest top three salary------------------------------------------------")
print(employee_taskcraft.nlargest(3, "Salary"))
