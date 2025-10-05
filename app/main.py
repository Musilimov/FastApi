from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from . import database, models, schemas, parser

app = FastAPI(title="Kaspi Product Parser API")

models.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "Kaspi Parser API работает 🚀"}

@app.get("/parse", response_model=schemas.ProductSchema)
def parse_product(db: Session = Depends(get_db)):
    data = parser.parse_kaspi_product()
    product = models.Product(**data)
    db.add(product)
    db.commit()
    db.refresh(product)
    return product
