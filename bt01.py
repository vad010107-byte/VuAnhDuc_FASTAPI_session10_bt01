from fastapi import FastAPI, status
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker
DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/ecommerce_db"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()
class ProductModel(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)
    sku = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    price = Column(Float, nullable=False)



Base.metadata.create_all(bind=engine)



class ProductCreate(BaseModel):
    sku: str
    name: str
    price: float


app = FastAPI()


@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):

    # 1. Mở Session
    db = SessionLocal()

    try:
        # 2. Tạo object Product
        new_product = ProductModel(
            sku=product.sku,
            name=product.name,
            price=product.price
        )


        db.add(new_product)

        
        db.commit()


        db.refresh(new_product)
        return {
            "message": "Product created successfully",
            "data": {
                "id": new_product.id,
                "sku": new_product.sku,
                "name": new_product.name,
                "price": new_product.price
            }
        }

    finally:
        db.close()

# cú pháp tạo môi trường ảo:python3 -m venv venv
# cú pháp kích hoạt máy ảo: source venv/bin/activate
# # cú pháp cài api:pip install fastapi uvicorn
# cú pháp chạy code: uvicorn main:app --reload
# tắt tiến trình chiếm post: lsof -i :8000
# skii tiến trình kill -9