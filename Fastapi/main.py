from fastapi import FastAPI
from models import Product

# To Test in UI , I have used below.
# @app.get('/')
# def greet(what_you_need_to_print):
#     return 'WELCOME TO NISHAAN FAST API',what_you_need_to_print


app = FastAPI()
@app.get('/')
def greet():
    return 'WELCOME TO NISHAAN FAST API'

products = [
    Product(id=1,name='Phone',description='budget phone',price='99',quantity=10),
    Product(id=2,name='laptop',description='gaming laptop',price='699',quantity=6),
    Product(id=3,name='Ipad',description='Marrow read',price='499',quantity=6)
]
@app.get('/products')
def get_all_products():
    return products


# @app.get('/product/{id}')
# def get_one_product(id : int):
#     return products[id-1]



@app.get('/product/{id}')
def get_one_product(id : int):
    for product in products:
        if product.id==id:
            return product
    return 'Product not found'


@app.post('/product')
def add_product(product : Product):
    products.append(product)
    return product