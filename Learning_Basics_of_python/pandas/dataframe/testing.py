import pandas as pd
import numpy as np
employee_taskcraft = pd.DataFrame({
    "Name": ["Sunam", "Arjun", "Zeeshan", "Vivek", "Mohit"],
    "Age": [24, np.nan, 27, 29, np.nan],
    "Department": ["IT", "HR", "IT", np.nan, "HR"],
    "Salary": [30000, 40000, np.nan, 55000, 35000]
})
department_count=employee_taskcraft["Department"].value_counts(normalize=True)*100
print(department_count)