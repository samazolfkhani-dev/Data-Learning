# # Ex1 ---------------------------------------------
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
# error_lines = []
# warning_lines = []
# error_count = 0
# info_count = 0
# warning_count = 0
# line_count = 0
# with open(BASE_DIR / "server.log" , 'r') as file:
#     for line in file:
#         if "ERROR" in line :
#             error_lines.append(line)
#             error_count += 1
#         elif "WARNING" in line :
#             warning_lines.append(line)
#             warning_count += 1
#         else :
#             info_count += 1
#         line_count += 1

# with open(BASE_DIR / "warning_file.txt" , 'w') as file:
#     file.writelines(warning_lines)
# with open(BASE_DIR / "error_file.txt" , 'w') as file:
#     file.writelines(error_lines)
# with open(BASE_DIR / "summary.txt" , 'w') as file:
#     file.write("Summary : ")
#     file.write(str(line_count))

# # Ex2 ---------------------------------------------
import csv
# users = {}
# with open(BASE_DIR / "activity.txt" , "r" ) as file :
#     read = csv.reader(file)
#     for row in read:
#         if row[0] in users:
#             users[row[0]].append(row[1])
#         else : 
#             users[row[0]] = [row[1]]
# print(users)
# download_users = []
# for user , action in users.items():
#     if "download" in action :
#         download_users.append(user)
# print(download_users)

# acitivity_list = []
# activity = {}
# for user, action in users.items() :
#     activity["username"] = user
#     activity["action_count"] = len(action)
#     acitivity_list.append(activity)
#     activity = {}

# header = ["username" , "action_count"]
# with open("activity_report.txt" , 'w') as file :
#     writer = csv.DictWriter(file , fieldnames=header)
#     writer.writeheader()
#     writer.writerows(acitivity_list)

# with open("activity_report.txt" , 'r') as file:
#     reader = csv.reader(file)
#     header = next(reader)
#     for row in reader :
#         print(row)

# Ex3 ------------------------------------------------
# customer_list = []
# customer_dict = {}
# with open(BASE_DIR / "customers.txt" , 'r') as file:
#     reader = csv.reader(file)
#     for row in reader :
#         if row[0].isdigit(): 
#             customer_dict["customer_id"] = row[0]
#             if row[1] != None and row[2] != None:
#                 customer_dict["name"] = row[1].strip()
#                 customer_dict["city"] = row[2].strip()
#                 customer_list.append(customer_dict)
#             else :
#                 customer_dict = {}
#         customer_dict = {}
# header = ["customer_id" , "name" , "city"]
# with open("cleaned_customers.txt" , 'w') as file :
#     writer = csv.DictWriter(file , fieldnames=header)
#     writer.writeheader()
#     writer.writerows(customer_list)

# Ex4 -------------------------------------------------
import json
with open(BASE_DIR / "users.json" , 'r') as file:
    r = json.load(file)

for l in r.values():
    for v in l:
        print(f"{v['name']} -> " , len(v.get("activities")))

for l in r.values():
    for v in l:
        if "download" in v["activities"]:
            print(v["name"])