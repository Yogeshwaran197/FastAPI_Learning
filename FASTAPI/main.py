from fastapi import FastAPI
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

@app.get("/products")
def products():
    with open("products.json", "r") as file:
        products = json.load(file)
    
    return products
