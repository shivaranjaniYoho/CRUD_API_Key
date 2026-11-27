from schemas import CustomerCreate, CustomerUpdate, CustomerResponse
from fastapi import FastAPI
from database import engine, Base
import models
from fastapi import Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Customer
from schemas import CustomerCreate, CustomerResponse
from auth import verify_api_key

# Create database tables
Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(title="Customer CRUD API")


@app.get("/")
def home():
    return {"message": "Customer CRUD API is running"}


# Create a new customer
@app.post("/customers", response_model=CustomerResponse)
def create_customer(
    customer: CustomerCreate,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    # Check whether email already exists
    existing_customer = db.query(Customer).filter(
        Customer.email == customer.email
    ).first()

    if existing_customer:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    # Create new customer
    new_customer = Customer(
        name=customer.name,
        email=customer.email,
        phone=customer.phone
    )

    db.add(new_customer)
    db.commit()
    db.refresh(new_customer)

    return new_customer


# Get all customers with pagination
@app.get("/customers", response_model=list[CustomerResponse])
def get_customers(
    page: int = 1,
    per_page: int = 10,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    if page < 1 or per_page < 1:
        raise HTTPException(
            status_code=400,
            detail="Page and per_page must be greater than 0"
        )

    customers = db.query(Customer).offset(
        (page - 1) * per_page
    ).limit(per_page).all()

    return customers


# Get a customer by ID
@app.get("/customers/{customer_id}", response_model=CustomerResponse)
def get_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    return customer


# Update customer details
@app.put("/customers/{customer_id}", response_model=CustomerResponse)
def update_customer(
    customer_id: int,
    customer_data: CustomerUpdate,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    # Check whether email belongs to another customer
    existing_customer = db.query(Customer).filter(
        Customer.email == customer_data.email,
        Customer.id != customer_id
    ).first()

    if existing_customer:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    customer.name = customer_data.name
    customer.email = customer_data.email
    customer.phone = customer_data.phone

    db.commit()
    db.refresh(customer)

    return customer


# Delete a customer
@app.delete("/customers/{customer_id}")
def delete_customer(
    customer_id: int,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    customer = db.query(Customer).filter(
        Customer.id == customer_id
    ).first()

    if customer is None:
        raise HTTPException(
            status_code=404,
            detail="Customer not found"
        )

    db.delete(customer)
    db.commit()

    return {"message": "Customer deleted successfully"}


# Get all customers with pagination and name search
@app.get("/customers", response_model=list[CustomerResponse])
def get_customers(
    page: int = 1,
    per_page: int = 10,
    name: str | None = None,
    db: Session = Depends(get_db),
    api_key: str = Depends(verify_api_key)
):
    if page < 1 or per_page < 1:
        raise HTTPException(
            status_code=400,
            detail="Page and per_page must be greater than 0"
        )

    query = db.query(Customer)

    # Search customer by name
    if name:
        query = query.filter(
            Customer.name.ilike(f"%{name}%")
        )

    customers = query.offset(
        (page - 1) * per_page
    ).limit(per_page).all()

    return customers
