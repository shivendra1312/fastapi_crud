from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

products = [
    {
        "id": 1,
        "name": "Laptop",
        "price": 50000,
        "color": "Black"
    },
    {
        "id": 2,
        "name": "Phone",
        "price": 25000,
        "color": "Blue"
    },
    {
        "id": 3,
        "name": "Headphones",
        "price": 3000,
        "color": "Black"
    }
]

class  hello(BaseModel):
    
    id: int
    name: str
    price: int
    color: str


@app.get("/")
def home():
    return {"message": "Hello World"}

@app.get("/all_product")
def all_product():
    return products
@app.get("/products")
def get_products(color: str):

    result = []

    for product in products:

        if product["color"] == color:
            result.append(product)

    return result

@app.post("/create_product")
def post_product(product:hello):
    product_data = product.model_dump()
    products.append(product_data)
    return {
    "message": "Product added successfully",
    "product": product_data
}

@app.put("/update_product/{id}")
def update_product(id: int, updated_product: hello):

    for index, product in enumerate(products):
        if product["id"] == id:
            products[index] = updated_product.model_dump()
            return {
                "message": "Product updated successfully",
                "product": products[index]
            }

    return {"message": "Product not found"}

@app.delete("/delete_product/{id}")
def delete_product(id: int):
    for index, product in enumerate(products):
        if product["id"] == id:
            products.pop(index)
            return {"sucess"}