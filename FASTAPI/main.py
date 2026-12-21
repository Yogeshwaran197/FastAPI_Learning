from h11._abnf import status_code
from fastapi import FastAPI, HTTPException, Path
import json


app = FastAPI()

@app.get("/")
def greet():
    return {
        "hello yogesh, welcome to our website"
    }

@app.get("/contact")
def contact():
    return {
        "name" : "yogi",
        "phone" : 9737737737,
        "github" : "www.github/Yogeshwaran197.com"
    }

def load_data():
    with open("products.json", "r") as file:
        return json.load(file)

@app.get("/products")
def products():
    products = load_data() 
    return products


@app.get("/products/{product_id}")
def product(product_id : int = 
    Path(...,
    description= "the id of products",
    examples=[1,2]
)):

    data = load_data()

    for item in data:
        if item["id"] == product_id:
            return item
        
    raise HTTPException(
        status_code = 404,
        detail = f"Product with 'id:{product_id}' does not exist"
    )

@app.get("/filter")
def filter_products(name : str = None):

    data = load_data()
    if data is None:
        return data
    
    filtered = []
    for d in data:
        if d["name"] == name:
            filtered.append(d)
    
    return filtered

    
 
