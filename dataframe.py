#1.student details

import pandas as pd

student_details = {
    "rollno":[1,2,3,4,5],
    "name":["kruti","nency","ridhhi","paras","darshit"],
    "gender":["female","female","female","male","male"],
    "course":["BSC-IT","BCA","BBA","B-TECH","BCOM"],
    "marks":[90,85,88,95,87]
} 
df=pd.DataFrame(student_details)
print("\nstudent details dataframe\n")
print(df)

#2.employee details

import pandas as pd

employee_details={
    "employee_id":[101,102,103,104,105],
    "name":["raj","ravi","mansi","sarang","sanidhya"],
    "department":["HR","IT","marketing","finance","HR"],
    "salary":[15000,18000,16000,28000,30000],
    "experience":["1 years","1.5 years","2 years","3 years","4 years"]
}
df=pd.DataFrame(employee_details)
print("\nemployee details dataframe\n")
print(df)

print("\nemployee information\n")
print(df.info())

print("\nemployee description\n")
print(df.describe())