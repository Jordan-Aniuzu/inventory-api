from fastapi.testclient import TestClient
from main import app

# CREATE TEST CLIENT
client = TestClient(app)

# TEST HOME ROUTE
def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "API IS RUNNING"}

# TEST GET ALL PRODUCTS
def test_get_all_products():
    response = client.get("/getAll")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# TEST GET SINGLE PRODUCT
def test_get_single_product():
    response = client.get("/getSingleProduct/1001")
    assert response.status_code == 200
    assert "ProductID" in response.json() or response.json()["message"] == "PRODUCT NOT FOUND"

# TEST STARTS WITH
def test_starts_with():
    response = client.get("/startsWith/s")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# TEST PAGINATE
def test_paginate():
    response = client.get("/paginate?start_id=1000&end_id=1100")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

# TEST CONVERT
def test_convert():
    response = client.get("/convert/1001")
    assert response.status_code == 200
    assert "message" in response.json() or "PriceEUR" in response.json()