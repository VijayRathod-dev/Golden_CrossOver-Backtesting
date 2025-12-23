import pandas as pd
import numpy as np 
import tabulate as tab

parameters = ['Name', 'Salary', 'Locaton']
df = pd.DataFrame(columns=parameters)
name = 'Vijay Rathod'
salary = 10000
location = "Mumbai"
data_points = [name , salary , location]

data = list(zip(parameters, data_points))
print(tab.tabulate(data , ['Parameters', 'Values'], tablefmt='psql'))
data_df = pd.DataFrame(data)
data_df.to_csv('output.csv', index=False)

print(df.head())