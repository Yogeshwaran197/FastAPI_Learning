
from h11._abnf import status_code
from anyio import abc
from fastapi import FastAPI, HTTPException, Path, Query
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
def filter_products(
    name : str = 
        Query(None,
        description = "name of the product",
        examples = ["Wireless Mouse"]
        )):

    data = load_data()
    if name is None:
        return data
    
    filtered = []
    for d in data:
        if d["name"] == name:
            filtered.append(d)
    
    return filtered

SORT_FIELDS = ["price","name","category"]
SORT_ORDER  = ["asc", "desc"]


@app.get("/sort")
def sort_products(
    sort_by : str = 
        Query(None,
            description="sort by price, name and category",
            example=["price"],
        ),
    order : str =
        Query("asc",
        description="order of sort, asc or desc"
        )
    ):


    if sort_by not in SORT_FIELDS:
        HTTPException(
            status_code = 404,
            detail = f"Invaild sort type '{sort_by}', choose from {SORT_FIELDS}"
        )

    if order not in SORT_FIELDS:
        HTTPException(
            status_code = 404,
            detail = f"Invaild sort order '{order}', choose from {SORT_ORDER}"
        )

    
    data = load_data()
    sort = []

    for d in data:
        sort.append(d)
    
    reverse = (order == "desc")
    sorted_products = sorted(
        sort,
        key = lambda s: s[sort_by],
        reverse = reverse,
    )

    return sorted_products
    

'''

PAGINATION
http://127.0.0.1:8000/paginate?page=1&limit=2

page -> which page you want
limit -> how many students(records) on one page

Formula:
start = (page - 1) * limit
end = start + limit

'''

@app.get("/paginate")
def paginate_products(
    page : int = Query(
        1, ge = 1,
        description="The page that you want to visit(start with 1)"
    ),
    limit : int = Query(
        2, ge=2, le =100,
        description="Limit of products that you wanna see per page"
    )
):

    data = load_data()
    products = []

    for d in data:
        products.append(d)

    start = (page -1) * limit
    end = start + limit

    page_product = products[start:end]

    return {
        "page" : page,
        "limit" : limit,
        "product" : page_product,
        "total_products" : len(products)
    }
    



    
 
