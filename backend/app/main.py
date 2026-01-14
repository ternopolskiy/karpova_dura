from fastapi import FastAPI, Depends, HTTPException, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlalchemy.orm import Session
from typing import List
import os
import shutil
from pathlib import Path
from . import models
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

app = FastAPI(title="Product Catalog API")

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Product Catalog API"}

@app.get("/products/all")
def get_all_products(db: Session = Depends(get_db)):
    products = db.query(models.Product).all()
    result = []
    for product in products:
        result.append({
            "id": product.id,
            "name": product.name,
            "description": product.description,
            "price": product.price,
            "image_url": product.image_url,
            "category": {
                "id": product.category.id,
                "name": product.category.name
            } if product.category else None,
            "reviews_count": len(product.reviews)
        })
    return {"products": result}

@app.get("/products/get/{id}")
def get_product(id: int, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    reviews = []
    for review in product.reviews:
        reviews.append({
            "id": review.id,
            "author": review.author,
            "rating": review.rating,
            "comment": review.comment
        })
    
    return {
        "id": product.id,
        "name": product.name,
        "description": product.description,
        "price": product.price,
        "image_url": product.image_url,
        "category": {
            "id": product.category.id,
            "name": product.category.name,
            "description": product.category.description
        } if product.category else None,
        "reviews": reviews
    }

@app.get("/init-data")
def init_sample_data(db: Session = Depends(get_db)):
    db.query(models.Review).delete()
    db.query(models.Product).delete()
    db.query(models.Category).delete()
    db.commit()
    
    categories = [
        models.Category(name="Электроника", description="Электронные устройства"),
        models.Category(name="Одежда", description="Модная одежда"),
        models.Category(name="Книги", description="Интересные книги")
    ]
    db.add_all(categories)
    db.commit()
    
    products = [
        models.Product(name="Смартфон 67", description="Мощный смартфон с отличной камерой", 
                      price=29999.99, image_url="https://storage.yandexcloud.net/mobiltelefon/october22/14/anons_conquest_s23_bezumnyj_flagman_s_teplovizorom_i_10_000_mach_picture2_0.jpg", category_id=1),
        models.Product(name="Ноутбук", description="Профессиональный ноутбук для работы", 
                      price=79999.99, image_url="https://static.insales-cdn.com/r/17_zmD8tcPQ/rs:fit:1000:0:1/plain/images/products/1/3851/537595659/2022-04-18_14-36-21.png@png", category_id=1),
        models.Product(name="Наушники Beats", description="Наушники с глубоким басом", 
                      price=4999.99, image_url="https://www.iqmac.ru/upload/resize_cache/iblock/1e6/800_600_140cd750bba9870f18aada2478b24840a/MQD02.jpg", category_id=1),
        models.Product(name="Футболка Red", description="Стильная красная футболка", 
                      price=1299.99, image_url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTCmMSFqsguDEIvEXw2yFDBgVA3MAYa3b04vg&s", category_id=2),
        models.Product(name="Джинсы Dark", description="Темные джинсы премиум качества", 
                      price=3499.99, image_url="https://dlstudio.store/wp-content/uploads/2024/09/%D0%94%D0%B6%D0%B8%D0%BD%D1%81%D1%8B-19-studio-6258-classic-dark-jeans.webp", category_id=2),
        models.Product(name="Python для начинающих", description="Лучшая книга по Python", 
                      price=899.99, image_url="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRevNMZYOBOQvytYrJrwrsHJcH11DYc8l-ATA&s", category_id=3)
    ]
    db.add_all(products)
    db.commit()
    
    reviews = [
        models.Review(product_id=1, author="Иван", rating=5, comment="Отличный телефон!"),
        models.Review(product_id=1, author="Мария", rating=4, comment="Хорошо, но дорого"),
        models.Review(product_id=2, author="Петр", rating=5, comment="Идеален для работы")
    ]
    db.add_all(reviews)
    db.commit()
    
    return {"message": "Data refreshed successfully", "products_count": len(products)}

@app.post("/upload-image/")
async def upload_image(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")
    
    file_extension = file.filename.split(".")[-1]
    file_name = f"{file.filename.rsplit('.', 1)[0]}_{os.urandom(8).hex()}.{file_extension}"
    file_path = UPLOAD_DIR / file_name
    
    with file_path.open("wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    image_url = f"http://127.0.0.1:8000/uploads/{file_name}"
    return {"image_url": image_url, "filename": file_name}

@app.put("/products/update-image/{product_id}")
def update_product_image(product_id: int, image_url: str, db: Session = Depends(get_db)):
    product = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    product.image_url = image_url
    db.commit()
    
    return {"message": "Image updated", "product_id": product_id, "image_url": image_url}
