import pandas as pd
import numpy as np
employee_taskcraft = pd.DataFrame({
    "Name": ["Sunam", "Arjun", "Zeeshan", "Vivek", "Mohit"],
    "Age": [24, np.nan, 27, 29, np.nan],
    "Department": ["IT", "HR", "IT", np.nan, "HR"],
    "Salary": [30000, 40000, np.nan, 55000, 35000]
})
print("---------------------------------isna-------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Department"].isna()])
print("---------------------------------notna-------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Age"].notna()])
print("---------------------------------isna with or-------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Salary"].isna() | employee_taskcraft["Age"].isna()])
print("---------------------------------isna with and-------------------------------------------------")
print(employee_taskcraft[employee_taskcraft["Salary"].isna() & employee_taskcraft["Age"].isna()])
print("---------------------------------dropna-------------------------------------------------")
print(employee_taskcraft.dropna(how="any"))#<-------------remove the row if only one value is NaN 
print(employee_taskcraft.dropna(how="all"))#<-------------remove the row if All values is NaN
print(employee_taskcraft.dropna(subset=["Age"]))#<--------specifiy which column needs check for NaN value
print(employee_taskcraft.dropna(axis=1))#<----------------remove all columns having atleast one missing value
print("--------------------------------how with subset-----------------------------------------")
print(employee_taskcraft.dropna(how="any", subset=["Age","Salary"]))
print("--------------------------------thresh-----------------------------------------")
print(employee_taskcraft.dropna(thresh=4))#<-------------minimum numbers of NaN required to keep a row
print("----------------------------------------mode---------------------------------------------------")
print(employee_taskcraft["Department"].mode())#<------------fill NaN with most frequent value
print("----------------------------------------three conditions together----------------------------------------------------")
print(employee_taskcraft.fillna({
    "Age": employee_taskcraft["Age"].median(),
    "Salary": employee_taskcraft["Salary"].mean(),
    "Department": "Unknown"
}))

print("-------------------------------ffill------------------------------------------")
print(employee_taskcraft["Age"].ffill())
print("-------------------------------bfill------------------------------------------")
print(employee_taskcraft["Age"].bfill())
print("-------------------------------fillna multiple columns------------------------------------------")
employee_taskcraft=employee_taskcraft.fillna({"Salary":30000,"Age":0,"Department":"Unknown"})
print(employee_taskcraft)
print("----------------------------------Select duplicate columns-------------------------------------------------")
duplicate_names = employee_taskcraft[employee_taskcraft.duplicated(subset=["Name"])]
print(duplicate_names)
print("-------------------------Count number of employee in each department-----------------------------")
print(employee_taskcraft["Department"].value_counts())
print("----------------------------------Reset Index with removing first index column-----------------------------------------------------------")
employee_taskcraft.reset_index(inplace=True,drop=True)
print(employee_taskcraft)
