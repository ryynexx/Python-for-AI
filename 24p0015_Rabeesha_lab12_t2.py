import pandas as pd

worklog = pd.read_csv('worklog.csv')
print("\nWorklog Data:\n:",worklog)


employees = pd.read_csv('employees.csv')
print("\nEmployees Data:\n:",employees)

merged_data = pd.merge(worklog,employees,on="EmployeeID")

print("nMerged data of Worklog and employees:\n",merged_data)
total_hours_emp = merged_data.groupby(['EmployeeID','Name'])['TaskHours']
total_hours_dep = merged_data.groupby('Department')['TaskHours'].sum()

print("Total Task hours of Employees\n:",total_hours_emp)
print("Total Task hours of Departments\n:",total_hours_dep)

def productivity(hours):
    if hours >= 12:
        return "High"
    elif 6 <= hours <= 11:
        return "Medium"
    else:
        return "Low"

merged_data["ProductivityLevel"] = merged_data["TaskHours"].apply(productivity)
print("Productivity Report:\n",merged_data)

top_2 = merged_data.sort_values(by="TaskHours", ascending=False).head(2)
print("Top 2 most hardworking Employees:\n",top_2)