from fastapi import FastAPI
from pydantic import BaseModel
from pymongo import MongoClient
import requests

# CREATE FASTAPI APP
app = FastAPI()

# CONNECT TO MONGODB ATLAS
client = MongoClient("mongodb+srv://jordananiuzu:SIDEMENxix123@kky3.4edz1.mongodb.net/?appName=KKY3")

# CREATE OR ACCESS DATABASE CALLED webservices_assignment
db = client["webservices_assignment"]

# CREATE OR ACCESS COLLECTION CALLED products
collection = db["products"]

# CREATE PYDANTIC MODEL FOR A PRODUCT
class Product(BaseModel):
    ProductID: int
    Name: str
    UnitPrice: float
    StockQuantity: int
    Description: str

# CREATE A SIMPLE HOME ROUTE TO CHECK IF THE API IS RUNNING
@app.get("/")
def home():
    return {"message": "API IS RUNNING"}

# RETURN ALL PRODUCTS FROM THE DATABASE
@app.get("/getAll")
def get_all_products():
    products = list(collection.find({}, {"_id": 0}))
    return products

# RETURN ONE PRODUCT USING THE PRODUCT ID
@app.get("/getSingleProduct/{product_id}")
def get_single_product(product_id: int):
    product = collection.find_one({"ProductID": product_id}, {"_id": 0})
    
    if product:
        return product
    return {"message": "PRODUCT NOT FOUND"}

# ADD A NEW PRODUCT TO THE DATABASE
@app.post("/addNew")
def add_new_product(product: Product):
    existing_product = collection.find_one({"ProductID": product.ProductID})
    
    if existing_product:
        return {"message": "PRODUCT ID ALREADY EXISTS"}
    
    collection.insert_one(product.dict())
    return {"message": "PRODUCT ADDED SUCCESSFULLY"}

# DELETE ONE PRODUCT USING THE PRODUCT ID
@app.delete("/deleteOne/{product_id}")
def delete_one_product(product_id: int):
    result = collection.delete_one({"ProductID": product_id})
    
    if result.deleted_count == 1:
        return {"message": "PRODUCT DELETED SUCCESSFULLY"}
    return {"message": "PRODUCT NOT FOUND"}

# RETURN ALL PRODUCTS WHERE THE NAME STARTS WITH A GIVEN LETTER
@app.get("/startsWith/{letter}")
def get_products_starting_with(letter: str):
    products = list(collection.find(
        {"Name": {"$regex": f"^{letter}", "$options": "i"}},
        {"_id": 0}
    ))
    return products

# RETURN PRODUCTS BETWEEN A START ID AND END ID IN A BATCH OF 10
@app.get("/paginate")
def paginate_products(start_id: int, end_id: int):
    products = list(collection.find(
        {"ProductID": {"$gte": start_id, "$lte": end_id}},
        {"_id": 0}
    ).sort("ProductID", 1).limit(10))
    
    return products

# CONVERT A PRODUCT PRICE FROM DOLLARS TO EUROS USING AN ONLINE API
@app.get("/convert/{product_id}")
def convert_product_price(product_id: int):
    product = collection.find_one({"ProductID": product_id}, {"_id": 0})
    
    if not product:
        return {"message": "PRODUCT NOT FOUND"}

    response = requests.get("https://api.exchangerate-api.com/v4/latest/USD")
    exchange_data = response.json()
    euro_rate = exchange_data["rates"]["EUR"]

    euro_price = round(product["UnitPrice"] * euro_rate, 2)

    return {
        "ProductID": product["ProductID"],
        "Name": product["Name"],
        "PriceUSD": product["UnitPrice"],
        "PriceEUR": euro_price
    }