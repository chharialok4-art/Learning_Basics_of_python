import pandas as pd
df4 = pd.DataFrame({
    "Name": ["Sunam", "Arjun"],
    "Salary": [30000,40000]
})
df5 = pd.DataFrame({
    "Name": ["Zeeshan", "Vivek"],
    "Department": ["IT", "HR"]
})
df3 = pd.DataFrame({
    "Name": ["Mohit"],
    "Age": [30]
})
df6 = pd.DataFrame({
    "Name": ["Sunam", "Arjun"],
    "Salary": [30000, 40000]
}, index=[1, 2])

df7 = pd.DataFrame({
    "Department": ["IT", "HR"]
}, index=[2, 3])
df_x = pd.DataFrame({
    "Employee": ["Sunam", "Arjun"],
    "Salary": [30000, 40000]
})
df_y = pd.DataFrame({
    "Employee": ["Zeeshan", "Mohit"],
    "Salary": [45000, 35000]
})
df_a = pd.DataFrame({"Name": ["Sunam"]}, index=[0])
df_b = pd.DataFrame({"Name": ["Arjun"]}, index=[0])
df_m = pd.DataFrame({
    "Name": ["Sunam", "Arjun"],
    "Age": [24, 25],
    "Salary": [30000, 40000]
})
df_n = pd.DataFrame({
    "Name": ["Zeeshan", "Mohit"],
    "Department": ["IT", "HR"],
    "Salary": [45000, 35000]
})
result=pd.concat([df_m,df_n],join="inner",ignore_index=True,sort=False,axis=0)
print(result)