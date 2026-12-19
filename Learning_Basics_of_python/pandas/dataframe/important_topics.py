import pandas as pd
import numpy as np
employee_taskcraft = pd.DataFrame({
    "Name": ["Sunam", "Arjun", "Zeeshan", "Vivek", "Mohit"],
    "Age": [24, np.nan, 27, 29, 36],
    "Department": ["IT", "HR", "IT", np.nan, "HR"],
    "Salary": [30000, 40000, np.nan, 55000, 35000]
})

print("-----------------------------------------crosstab-----------------------------------------------------------")
print(pd.crosstab(employee_taskcraft["Department"],employee_taskcraft["Age"]))
print("-----------------------------show percentage of each department age wise----------------------------------------------------")
department_age_percentage=pd.crosstab(employee_taskcraft["Department"],employee_taskcraft["Age"],normalize="index") * 100
print(department_age_percentage)
print("-------------groupby with statistical analysis by giving column name----------------------------")
department_summary=employee_taskcraft.groupby("Department").agg(Average_Salary=("Salary", "mean"),
                                                                 Maximum_Age=("Age", "max"),
                                                                Minmun_Age=("Age","min"),
                                                                Number_Employee=("Name","count"))
print("-----------------------------------create new dataframe with cleaned dataset-----------------------------------------------------")
employee_cleaned = employee_taskcraft.fillna({
    "Age": 0,
    "Salary": 30000,
    "Department": "Unknown"
})

print("Create a new DataFrame named employee_multi_sorted:")
print("1. Sort by Department in ascending order.")
print("2. Within each department, sort by Salary in descending order.")
print("3. Put missing values at the end.")
print("4. Do not modify the original DataFrame.")
employee_multi_sorted = employee_taskcraft.sort_values(
    by=["Department", "Salary"],
    ascending=[True, False],
    na_position="last"
)
print("----------------------------------")
#- Age >= 28 AND Salary >= 50000 → "Top_Performer"
#- Age >= 25 AND Department == "IT" → "Technical_Employee"
#- Department == "HR" → "HR_Employee"
#- Any missing Age, Department, or Salary → "Incomplete"
#- Otherwise → "Regular_Employee"
employee_taskcraft["Employee_Status"]=employee_taskcraft.apply(lambda x: "Top_Performer" if (x["Age"]>=28 and x["Salary"]>=50000) else "Technical_Employee" if (x["Age"]>=25 and x["Department"]=="IT") else "HR_Employee" if (x["Department"]=="HR") else "Incomplete" if (pd.isna(x["Department"]) or pd.isna(x["Age"]) or pd.isna(x["Salary"])) else "Regular_Employee",axis=1)
print(employee_taskcraft)