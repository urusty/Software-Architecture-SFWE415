from fastapi import Depends, FastAPI, HTTPException, Query
from sqlalchemy import func, or_, select
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Product
from app.schemas import ProductOut, ProductPage

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Product Service", version="1.0.0", description="Product catalog and inventory API")


@app.get("/health", tags=["health"])
def health():
    return {"status": "ok", "service": "product-service"}


@app.get("/products", response_model=ProductPage, tags=["products"])
def list_products(
    q: str | None = Query(default=None, min_length=1),
    category: str | None = None,
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    filters = [Product.active.is_(True)]
    if category:
        filters.append(Product.category_id == category)
    if q:
        term = f"%{q.strip()}%"
        filters.append(or_(Product.name.ilike(term), Product.description.ilike(term)))
    total = db.scalar(select(func.count()).select_from(Product).where(*filters)) or 0
    query = select(Product).where(*filters).order_by(Product.id).offset((page - 1) * page_size).limit(page_size)
    return ProductPage(items=list(db.scalars(query)), page=page, page_size=page_size, total=total)


@app.get("/products/{product_id}", response_model=ProductOut, tags=["products"])
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.scalar(select(Product).where(Product.id == product_id, Product.active.is_(True)))
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
