import pandas as pd
import numpy as np
from pathlib import Path
BASE_PATH=Path(__file__).resolve().parent
file_path=BASE_PATH/"sample_file.csv"
directory=pd.read_csv(file_path , index_col="Unnamed: 0")
print(directory)
get_columns=directory.columns
print(get_columns)
new_data=[
    [100,201,np.nan,np.nan,np.nan,33,"$200,100,000","2008-2010",30,"$700,200,00",[40]],
    [200,301,np.nan,np.nan,np.nan,34,"$230,300,000","2009-2010",33,"$720,240,00",[70]],
    [500,201,np.nan,np.nan,np.nan,33,"$270,100,800","2006-2007",40,"$750,230,00",[90]]
    ]
print("--------------------------Append new into old-------------------------------------------------------")
customize_new_data=pd.DataFrame(
    new_data,
    columns=get_columns,
)
# print("Input data length:-",len(customize_new_data))
# print("Present data length:-",len(get_columns))
directory = pd.concat(
    [directory, customize_new_data],
    ignore_index=True
)
directory.to_csv(file_path, index=False)
print("-------------------------------- Final DataFrame --------------------------------")
print(pd.read_csv(file_path))



# Important read_csv() parameters
#---------------------------------
#header	:Specifies the header row
#names	:Assigns column names
#usecols	:Selects specific columns
#nrows	:Reads a limited number of rows
#skiprows	:Skips selected rows
#index_col	:Uses a column as the DataFrame index
#sep	:Specifies the delimiter
#dtype	:Specifies column data types
#encoding	:Specifies file encoding