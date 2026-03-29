import pandas as pd
from pymongo import MongoClient

# CONNECT TO MONGODB ATLAS
client = MongoClient("mongodb+srv://jordananiuzu:SIDEMENxix123@kky3.4edz1.mongodb.net/?appName=KKY3")

# CREATE OR ACCESS DATABASE CALLED webservices_assignment
db = client["webservices_assignment"]

# CREATE OR ACCESS COLLECTION CALLED products
collection = db["products"]

# READ THE CSV FILE INTO A DATAFRAME
df = pd.read_csv(r"C:\Users\jordo\OneDrive\Desktop\inventory-api\products.csv")

# CONVERT THE DATAFRAME INTO A LIST OF DICTIONARIES
data = df.to_dict(orient="records")

# OPTIONAL STEP TO CLEAR OLD DATA BEFORE INSERTING AGAIN
collection.delete_many({})

# INSERT ALL RECORDS INTO THE MONGODB COLLECTION
collection.insert_many(data)

# PRINT MESSAGE TO CONFIRM THE DATA WAS INSERTED
print("DATA INSERTED INTO PROJEECT")