# Sort a list of employee dictionaries by department, then by salary in descending order.

# Suppose the data is :
employees = [
    {"name": "Harry"   , "department": "Engineering", "salary": 120000},
    {"name": "Ron"     , "department": "Sales"      , "salary": 90000 },
    {"name": "Hermione", "department": "Engineering", "salary": 140000},
    {"name": "Draco"   , "department": "Sales"      , "salary": 110000},
]

# By Department : 
sorted_list_1 = sorted(employees, key=lambda s : s["department"])
print("List 1 : ",sorted_list_1)

# By Salary :
sorted_list_2 = sorted(employees, key=lambda s : s["salary"])
print("List 2 : ",sorted_list_2)

# just for kicks ! 😘