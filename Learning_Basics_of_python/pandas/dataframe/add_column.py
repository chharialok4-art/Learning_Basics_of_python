import pandas as pd
import numpy as np
employees = pd.DataFrame({
    "Name": ["Aman", "Alok", "Neeraj", "Vivek", "Ankur"],
    "Age": [24, 25, 27, 29, 26],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [30000, 40000, 45000, 55000, 35000]  
})
s001=pd.Series([101,102,103,104,105])
print("-------------------------------------Insert--------------------------------------------------------")
employees.insert(0,"Index_values",s001)
print(employees)
print("---------------------------------Assign--------------------------------------------------------")
employees=employees.assign(Annul_Salary=employees["Salary"]*12,
                            Combine_Salary=(employees["Salary"]*12)+5000)
print(employees)
print("---------------------------------Map--------------------------------------------------------")
employees["Salary_Catagory"]=employees["Salary"].map(lambda X: "Standard" if X<=45000 else "High")
print(employees)
print("---------------------------------Map predefined mapping--------------------------------------------------------")
salary_mapping = {
    30000: "Low",
    35000: "Low",
    40000: "Medium",
    45000: "High",
    55000: "High"
}
employees["Salary_Level"]=employees["Salary"].map(salary_mapping)
print(employees)
print("---------------------------------salary increment for IT Department------------------------------------------")
employees["Salary"]=employees.apply(lambda x:(x["Salary"]+5000) if x["Department"]=="IT" else x["Salary"],axis=1)
print(employees)
print("---------------------------------array condition------------------------------------------")
conditions = [
    employees["Age"] >= 28,
    employees["Age"] >= 25
]
choices = ["Senior", "Mid-Level"]
employees["Experience_Level"] = np.select(
    conditions,
    choices,
    default="Junior"
)
print(employees)
employees.insert(2, "Bonus", 8000)
print(employees)
employees_Bonus = pd.DataFrame({
    "Name": ["Aman", "Alok", "Neeraj", "Vivek", "Ankur"],
    "Bonus": [1000, 4000, 6000, 9000, 12000]
})
print("-------------------------Clip-------------------------------------------------------")
employees_Bonus["Bonus"]=employees_Bonus["Bonus"].clip(lower=3000,upper=7000)
print(employees_Bonus)
print("------------------------------------Where----------------------------------------------------")
employees_Bonus["Tax"]=employees_Bonus["Bonus"].where(employees_Bonus["Bonus"]>=6000,None)
print(employees_Bonus)
print("------------------------------------Mask(Opposite of Where)----------------------------------------------------")
employees_Bonus["Tax"]=employees_Bonus["Bonus"].where(employees_Bonus["Bonus"]>=True,False)
print(employees_Bonus)