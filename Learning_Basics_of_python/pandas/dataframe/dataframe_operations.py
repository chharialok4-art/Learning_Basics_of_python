import pandas as pd
import numpy as np
employee_data = {
    "Name": ["Rahul", "Priya", "Amit", "Neha", "Karan"],
    "Age": [25, 29, 35, 27, 31],
    "Salary": [30000, 45000, 60000, 40000, 55000],
    "Department": ["IT", "HR", "IT", "Finance", "HR"]
}
emply_dataframe=pd.DataFrame(employee_data)
emply_dataframe["Age"] = emply_dataframe["Age"].astype("Int64")

emply_dataframe["Salary"] = emply_dataframe["Salary"].astype("float64")

emply_dataframe["Name"] = emply_dataframe["Name"].astype("string")

emply_dataframe["Department"] = emply_dataframe["Department"].astype("string")
print("-------------------------------Greater smaller---------------------------------------------------")
print(emply_dataframe[emply_dataframe["Age"]>=29])
print("-------------------------------Multiple Conditions---------------------------------------------------")
print(emply_dataframe[(emply_dataframe["Age"] > 25) & (emply_dataframe["Salary"]>40000)])
print("-------------------------------Max---------------------------------------------------")
print(emply_dataframe["Salary"].max())
print("-------------------------------Index Operation---------------------------------------------------")
print(emply_dataframe[emply_dataframe["Department"]=="IT"])
print("-------------------------------Mean Median---------------------------------------------------")
print("Median:-",emply_dataframe["Salary"].median(),"Mean:-",emply_dataframe["Salary"].mean())
print("-------------------------------head---------------------------------------------------")
print(emply_dataframe.head())
print("-------------------------------tail---------------------------------------------------")
print(emply_dataframe.tail())
print("-------------------------------Find columns---------------------------------------------------")
print(emply_dataframe.columns.to_list())
print("-------------------------------Find total Index------------------------------------------")
print(emply_dataframe.index)
print("-------------------------------Find total dimension------------------------------------------")
print(emply_dataframe.ndim)
print("-------------------------------specific data------------------------------------------")
print(emply_dataframe.loc[0:2,["Name","Salary"]])
print("-------------------------------Print Row and Column------------------------------------------")
print(emply_dataframe.iloc[2:4,0:3])
print("-------------------------------Accessing Single cell------------------------------------------")
print(emply_dataframe.at[1,"Salary"])
print(emply_dataframe.iat[1,2])
print("-------------------------------Sort value by Column------------------------------------------")
print(emply_dataframe.sort_values(by="Salary",ascending=True))
print("-------------------------------Test------------------------------------------")
print(emply_dataframe.loc[1:3, ["Name", "Salary"]])
print("-------------------------------Info------------------------------------------")
print(emply_dataframe.info())
print("-------------------------------Describe------------------------------------------")
print(emply_dataframe.describe())
print("--------------------------------sort with notna------------------------------------------------------")
mask = emply_dataframe["Salary"].notna()
result = (emply_dataframe.loc[mask, ["Name", "Salary"]].sort_values(by="Salary", ascending=False))
print(result)
print("---------------------------------number of unique Department------------------------------------------------------------")
total_department = emply_dataframe["Department"].nunique()
print(total_department)
print("-------------------set index Name column--------------------------------")
emply_dataframe.set_index("Name",inplace=True)
print(emply_dataframe.loc["Neha"])
print("--------------------------Salary hike 10 percent---------------------------------------")
emply_dataframe.loc[emply_dataframe["Department"]=="HR","Salary"] *= 1.10 
print("-----------------------------Change HR to Human resource using LOC------------------------------------------------------")
emply_dataframe.loc[emply_dataframe["Department"]=="HR","Department"] = "Human Resource"
print("-----------------------------count number of employee in each department------------------------------------------------------")
print(emply_dataframe["Department"].value_counts())
print("------------------------------total employee in each department and sort count wise--------------------------------------------")
print(emply_dataframe["Department"].value_counts().sort_values(ascending=True))
