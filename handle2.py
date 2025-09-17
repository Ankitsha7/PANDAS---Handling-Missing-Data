#fillna()
#fillna(value, inplace=True)
import pandas as pd 

data = {
    "Name":['Ram', None, 'Ghanshyam', 'Ravi', 'Sita', 'Gita', 'Ankit', 'Ashok'],
    "Age":[20, None, 30, 25, 22, 28, 24, 23],
    "Salary":[20000, None, 40000, 50000, 60000, 70000, 80000, 90000],
    "Performance score":[85, None, 95, 80, 75, 88, 92, 89]
}
df = pd.DataFrame(data)
print(df)

#df.fillna(0, inplace=True)
#print(df)
 

#df.fillna(0, inplace=True)

df['Age'].fillna(df['Age'].mean(), inplace=True)
print(df)