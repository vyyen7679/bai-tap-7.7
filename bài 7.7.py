#Bài 1:
# 1.Write python program:
# a)Convert two lists into a dictionary

keys = ["ten", "tuoi", "lop"]
values =["Vy", 19,"AS"]

my_dict = dict(zip(keys,values))
print(my_dict)
# b)Merge two Python dictionaries into one
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

merged =dict1.copy() #sao chép dữ liệu góc
merged.update(dict2) #thêm vào
print(merged)

# c)Print the value of key ‘history’ from the below dict
sample_dict = {
    "class": {
        "student": {
            "name": "Mike",
            "marks": {
                "physics": 70,
                "history": 80
            }
        }
    }
}


print(sample_dict["class"]["student"]["marks"]["history"])

# d)Initialize dictionary with default values

employees = ["Kelly", "Emma", "John"]
defaults ="chua co luong"

emp_dict = {name: defaults for name in employees}
print(emp_dict)
# e)Create a dictionary by extracting the keys from a given dictionary
employees = {
1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
1002: {"name": "Bob", "department": "Sales", "salary": 50000},
1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
1005: {"name": "Eve", "department": "Sales", "salary": 55000}
}
keys = ["name", "salary"]
simple_dict = {}
for emp_id, info in employees.items():
    simple_dict[emp_id] = {k: info[k] for k in keys}

print(simple_dict)
# f)Delete a list of keys from a dictionary
keys_to_delete = ["department", "name"]
for key in keys_to_delete:
    for emp_id, info in employees.items():
        if key in info:
            del info[key]
print(simple_dict)
# g)Check if a value exists in a dictionary
value_to_check = "Alice"
exists = any(value_to_check in info.values() for info in employees.values())
print(exists)
# h)Rename key of a dictionary

employees = {
1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
1002: {"name": "Bob", "department": "Sales", "salary": 50000},
1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
1005: {"name": "Eve", "department": "Sales", "salary": 55000}
}

for emp_id, info in employees.items():
    if "name" in info:
        info["full_name"] = info.pop("name")
print(employees)
# i)Get the key of a minimum value from the following dictionary

salary = {emp_id: info["salary"] for emp_id, info in employees.items()}
min_id = min(salary, key=salary.get)
print(f"nhan vien co luong thap nhat la ID: {min_id}, luong: {salary[min_id]}")

# j)Change value of a key in a nested dictionary

employees[1001]["salary"] = 80000
print(employees[1001])





# 2.Write a Python program that counts the number of times characters appear in a text paragraph.

s = ("Write a Python program that counts the number "
     "of times characters appear in a text paragraph.")

stats = {}
for c in s:
    if s is None:
        stats[c] = 1
    else:
        stats[c] = stats.get(c,0) + 1
print(stats)



# 3.Write a program using a dictionary containing keys starting from 1 and values​​containing prime numbers less than a value N.

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False
    return True

N = int(input("Nhap gia tri N:"))
prime_dict = {}
key = 1

for i in range(2,N):
    if is_prime(i):
        prime_dict[key] = i
        key += 1
print(prime_dict)

# Bài 2:
# Restructuring the company data: Suppose you have a dictionary that contains information about employees at a company. Each employee is identified by an ID number, and their information includes their name, department, and salary. You want to create a nested dictionary that groups employees by department so that you can easily see the names and salaries of all employees in each department.
# Write a Python program that when given a dictionary, employees, outputs a nested dictionary, dept_employees, which groups employees by department.

employees = {
1001: {"name": "Alice", "department": "Engineering", "salary": 75000},
1002: {"name": "Bob", "department": "Sales", "salary": 50000},
1003: {"name": "Charlie", "department": "Engineering", "salary": 80000},
1004: {"name": "Dave", "department": "Marketing", "salary": 60000},
1005: {"name": "Eve", "department": "Sales", "salary": 55000}
}

dept_employee ={}

for emp_id, info in employees.items():
    dept = info["department"]
    salary = info["salary"]
    name = info["name"]

#nếu chưa có phòng ban
    if dept not in dept_employee:
        dept_employee[dept] = {}

#thêm nhân viên vào phòng ban
    dept_employee[dept][name]=salary

print(dept_employee)


