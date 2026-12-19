import pandas as pd
employees = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104],
    "Name": ["Sunam", "Arjun", "Zeeshan", "Vivek"]
})

salaries = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 105],
    "Salary": [30000, 40000, 45000, 50000]
})
print("---------------------------------Outer Join----------------------------------------------------------")
employees_salaries=pd.merge(employees,salaries,how="outer",on="Employee_ID")
print(employees_salaries)

employees = pd.DataFrame({
    "Employee_ID": [101, 102, 103],
    "Name": ["Sunam", "Arjun", "Zeeshan"],
    "Department": ["IT", "HR", "IT"]
})
salaries = pd.DataFrame({
    "Employee_ID": [101, 102, 103],
    "Name": ["Sunam Kumar", "Arjun Sharma", "Zeeshan Khan"],
    "Salary": [30000, 40000, 45000]
})
print("----------------------------------------------Inner---------------------------------------------")
employees_salaries=pd.merge(employees,salaries,how="inner",on="Employee_ID")
print(employees_salaries)
print("----------------------------------Inner with suffixes-----------------------------------------")
emp_saly=pd.merge(employees,salaries,how="inner",on="Employee_ID",suffixes=("_Emp","_Pay"))
print(emp_saly)
import pandas as pd
df1 = pd.DataFrame({
    "Name": ["Sunam", "Arjun"],
    "Age": [24, 25]
})
df2 = pd.DataFrame({
    "Name": ["Zeeshan", "Vivek"],
    "Age": [27, 29]
})
print("-----------------------------------concetination----------------------------------------------------")
concetinetion_df1_df2=pd.concat([df1,df2],axis=0,ignore_index=True)
print(concetinetion_df1_df2)
print("-----------------------------------concatination with join-----------------------------------------------")
df4 = pd.DataFrame({
    "Name": ["Sunam", "Arjun"],
    "Age": [24, 25]
})
df5 = pd.DataFrame({
    "Name": ["Zeeshan", "Vivek"],
    "Age": [27, 29]
})
df3 = pd.DataFrame({
    "Name": ["Mohit"],
    "Age": [30]
})
concetinetion_df4_df5=pd.concat([df4,df5],axis=0,ignore_index=True,join="inner")
print(concetinetion_df4_df5)

df4 = pd.DataFrame({
    "Name": ["Sunam", "Arjun"],
    "Salary": [30000,40000]
})
df5 = pd.DataFrame({
    "Name": ["Zeeshan", "Vivek"],
    "Department": ["IT", "HR"]
})
print("------------------------------------outer-----------------------------------------------------")
concetinetion_df4_df5=pd.concat([df4,df5],axis=0,ignore_index=True,join="outer")
print(concetinetion_df4_df5)
print("------------------------------------inner-----------------------------------------------------")
concetinetion_df4_df5=pd.concat([df4,df5],axis=0,ignore_index=True,join="inner")
print(concetinetion_df4_df5)
print("--------------Verify_integrity(if Sunam and Arjun share same index then it raise error)-------------------------------------------------")
df_a = pd.DataFrame({"Name": ["Sunam"]}, index=[0])
df_b = pd.DataFrame({"Name": ["Arjun"]}, index=[0])
# result = pd.concat([df_a, df_b],verify_integrity=True,axis=0,ignore_index=False)
# print(result)
print("-------------------------------concetination with sort---------------------------------------------------")
df_x = pd.DataFrame({
    "Employee": ["Sunam", "Arjun"],
    "Salary": [30000, 40000]
})
df_y = pd.DataFrame({
    "Employee": ["Zeeshan", "Mohit"],
    "Salary": [45000, 35000]
})
final_employees=pd.concat([df_x,df_y],ignore_index=True,axis=0,join="outer",sort=True)
print(final_employees)