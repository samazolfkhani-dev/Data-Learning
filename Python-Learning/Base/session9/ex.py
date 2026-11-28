# Ex1 ----------------------------------------------------
users = [
    {"id": 1, "name": "Ali", "age": "25", "salary": "15000"},
    {"id": 2, "name": "Sara", "age": "unknown", "salary": "20000"},
    {"id": 3, "name": "Reza", "age": "-5", "salary": "12000"},
    {"id": 4, "name": "Mina", "age": "30", "salary": None},
    {"id": 5, "name": "", "age": "22", "salary": "18000"},
    {"id": 6, "name": "Nima", "age": "28", "salary": "25000"},
    {"id": 7, "age": "35", "salary": "17000"},
    {"id": 8, "name": "Zahra", "age": "40", "salary": "-100"}
]

def valid_users(user_list):
    for user in user_list:
        try:
            if "id" and "name" and "age" and "salary" not in user.keys():
                raise ValueError("Lack Of Neccessary Keys!")
            if user["age"].isdigit() and user["salary"].isdigit():
                user["age"] = int(user.get("age"))
                user["salary"] = int(user.get("salary"))
            else :
                raise TypeError("Age And Salary should be digit!")
            if user.get("salary") < 0 :
                raise TypeError("Salary Can not be negative!")
            print(user)
        except Exception as e:
            print(e)

valid_users(users)

# Ex2 --------------------------------------------------------
class InventoryError(Exception):
    def __init__(self , name):
        super().__init__(f"Error : ")

class ProductNotFoundError(InventoryError):
    def __init__(self , name):
        self.name = name
        super().__init__(f"No Inventory With This Name : {self.name}")

class InsufficientStockError(InventoryError):
    def __init__(self , stock):
        super().__init__(f"Not Enough Stock!")

class InvalidQuantityError(InventoryError):
    def __init__(self , stock):
        super().__init__(f"Invalid Qunatity!")

inventory = {
    "Laptop": 10,
    "Mouse": 50,
    "Keyboard": 15
}

def add_stock(inventory, product, quantity):
    pass

def remove_stock(inventory, product, quantity):
    if product not in inventory.keys():
        raise ProductNotFoundError("Np Product!")

# Ex3 --------------------------------------------------------
import json

def load_users(filename):
    with open(filename , 'r') as file:
        reader = json.load(file)
        print(reader)

try : 
    load_users("/home/sama/Data-Learning/Python-Learning/Base/session8/user.json")
except FileNotFoundError as e:
    print(e)
except PermissionError as e2:
    print(e2)

