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