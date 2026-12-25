
from h11._abnf import status_code
from pydantic import BaseModel, Field, field_validator, computed_field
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

def save_data(data):
    with open("products.json", "w") as file:
        json.dump(data, file, indent=4)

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

class Product(BaseModel):
    id : int = Field(..., examples=[1,2,3])
    name : str = Field(..., min_length=2, max_length=50)
    description : str = Field(..., description = "description about the product")
    price  : float = Field(..., description = "price of the porduct" )
    category : str = Field(..., max_length=50)
    in_stock :  bool = Field(...,  description = "wheather product in stock or not")
    quantity : int = Field(... , description= "quantity of the product")
    

    #Custom Rule : Name must contain only letters and spaces
    @field_validator("name")
    @classmethod
    def check_name(cls, value):
        if not value.replace(" ", "").isalpha():
            raise ValueError("Name must contain only letters and spaces")
        
        return value.title()

    @computed_field
    @property
    def is_expensive(self) -> str :
        if self.price < 1000:
            return "cheap"
        elif self.price >=  1000 and self.price <= 2000:
            return "affordable"
        else:
            return "expensive"


@app.post("/create", status_code=201)
def create_product( product : Product):
    
    data = load_data()

    for p in data:
        if p["id"] == product.id:
            raise HTTPException(
                status_code=400,
                detail=f"Product with ID '{product.id}' already exists." 
    )

    
    data.append(product.model_dump())
    save_data(data)
        

    return {
        "message": "Product created Successfully",
        "product": product
    }
    

class ProductUpdate(BaseModel):
    name: str | None = Field(None, min_length=2, max_length=50)
    description: str | None = None
    price: float | None = None
    category: str | None = Field(None, max_length=50)
    in_stock: bool | None = None
    quantity: int | None = None


@app.put("/update_product/{product_id}")
def update_product(
    product_update : ProductUpdate,
    product_id : int = Path(
        description= "id of the product to update the details",
        examples=[1]
    )
    ):

    data = load_data()

    index = next(
        (i for i, p in enumerate(data) if p["id"] == product_id),
        None
    )

    if index is None:
        raise HTTPException(status_code=404, detail="Product not found")


    existing = data[index]

    update = product_update.model_dump(exclude_unset=True)

    for key, value in update.items():
        existing[key] = value
    
    product = Product(**existing)

    data[index] = product.model_dump()
    save_data(data)


    return {
        "message" : "updated the product details",
        "products " : product
    }


@app.delete('/delete/{product_id}')
def delete_products(
    product_id : int  = Path(
        description = "ID of the product",
        examples= [1,2,3]
        )
    ):


    data = load_data()

    index = next(
        i for i, p in enumerate(data) if p['id'] == product_id
    )

    if index is None:
        raise HTTPException(
            status_code=404, 
            detail="Product with this 'id' not found"
        )

    
    del data[index]
    save_data(data)

    return {
        "message" : "Deleted the requested product details succesfully",
        "product" : data
    }





 
