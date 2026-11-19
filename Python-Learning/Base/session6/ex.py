# Ex1 -----------------------------------------------
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
l = ["Positive" if n %2 == 0 else "Negative" for n in numbers]
print(l)

# Ex2 -----------------------------------------------

users = [
    {"name": "Sara", "age": 20},
    {"name": "Ali", "age": 24},
    {"name": "Mina", "age": 22},
    {"name": "Reza", "age": 18}
]
print([user["name"] for user in users if user["age"] >= 21])

# Ex3 ------------------------------------------------------
prices = {"book": 80, "laptop": 900, "mouse": 50,
          "monitor": 250}
print({k : v * 1.15 for k , v in prices.items() if v > 100})

# Ex4 ------------------------------------------------------
matrix = [[1, 6, 3], [8, 2, 9], [4, 7, 5]]
flat_list = [n for rows in matrix for n in rows if n >= 5]
print(flat_list)

# Ex5 -----------------------------------------------------
inventory = {
    "Laptop": (3, 500),
    "Mouse": (20, 15),
    "Monitor": (5, 250),
    "Keyboard": (10, 40)
}
print({k : v[0]*v[1] for k , v in inventory.items() if v[0]*v[1]>= 1000})

# Ex6 ------------------------------------------------------
products = {
    "Laptop": (10, 800),
    "Mouse": (50, 20),
    "Keyboard": (25, 45),
    "Monitor": (15, 250),
    "Headphone": (30, 70),
    "Tablet": (8, 400)
}
new_dict = {k : v[0] * v[1] for k , v in products.items() if (v[0] * v[1]) > 2000}
print(new_dict)
dict2 = {k : "High Stock" if v[0] > 30 else "Normal Stock" if v[0] >= 10 else "Low Stock" for k , v in products.items()}
print(dict2)

# Ex7 -----------------------------------------------------------
employees = [
    {"id": 101, "name": "Sara", "department": "IT", "salary": 5000},
    {"id": 102, "name": "Ali", "department": "HR", "salary": 3500},
    {"id": 103, "name": "Mina", "department": "IT", "salary": 6500},
    {"id": 104, "name": "Reza", "department": "Finance", "salary": 4500},
    {"id": 105, "name": "Tara", "department": "HR", "salary": 5500},
    {"id": 106, "name": "Nima", "department": "IT", "salary": 4000}
]
print({v["id"] : v["name"] for v in employees})
print([employee for employee in employees if employee["department"] == "IT"])
print({emp["name"] : "Senior Salary" if emp["salary"] >= 6000 else "Mid Salary" if emp["salary"] > 4000 and emp["salary"] < 6000 else "Junior Salary" for emp in employees})

# Ex8 ------------------------------------------------------------- 
matrix = [
    [12, 5, 8, 20],
    [7, 15, 3, 11],
    [18, 6, 25, 9],
    [4, 14, 10, 22]
]
print([number for rows in matrix for number in rows if number > 10])
print([number for index , rows in enumerate(matrix) for number in rows if index % 2 == 0])

# Ex9 ------------------------------------------------------------
products = {
    "P1": {"name": "Laptop", "price": 800, "category": "Electronics"},
    "P2": {"name": "Mouse", "price": 20, "category": "Accessories"},
    "P3": {"name": "Monitor", "price": 250, "category": "Electronics"},
    "P4": {"name": "Keyboard", "price": 45, "category": "Accessories"},
    "P5": {"name": "Tablet", "price": 400, "category": "Electronics"}
}

sales = [
    {"customer": "C1", "product": "P1", "quantity": 2},
    {"customer": "C2", "product": "P2", "quantity": 5},
    {"customer": "C1", "product": "P3", "quantity": 3},
    {"customer": "C3", "product": "P1", "quantity": 1},
    {"customer": "C2", "product": "P4", "quantity": 4},
    {"customer": "C3", "product": "P5", "quantity": 2},
    {"customer": "C1", "product": "P2", "quantity": 10},
    {"customer": "C4", "product": "P3", "quantity": 2}
]
print(set([sale["customer"] for sale in sales]))
print({product_id : sum(
    sale["quantity"] * products[product_id]["price"] 
    for sale in sales
) for product_id in products})

print({customer_id: sum(
    sale["quantity"] * products[sale["product"]]["price"]
    for sale in sales
    if sale["customer"] == customer_id
) for customer_id in {s["customer"] for s in sales}})

print({product_id : sum(
    s["quantity"] for s in sales if s["product"] == product_id
) 
for product_id in {sale["product"] for sale in sales} if sum(
    s["quantity"] for s in sales if s["product"] == product_id
) > 5})