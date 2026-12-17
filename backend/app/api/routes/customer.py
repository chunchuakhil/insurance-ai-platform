from fastapi import APIRouter

customer_router = APIRouter(prefix="/customers", tags=["Customers"])

from fastapi import Depends, status
from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException, status

from app.core.dependencies import get_db
from app.api.schemas.customer import CustomerCreate, CustomerResponse
from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository
from sqlalchemy.exc import IntegrityError


@customer_router.post(
    "/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED
)
def create_customer(request: CustomerCreate, db: Session = Depends(get_db)):
    customer = Customer(**request.model_dump())
    repository = CustomerRepository(db)

    try:
        return repository.create(customer)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Customer email already exists")


@customer_router.get("/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db)):
    repository = CustomerRepository(db)
    customer = repository.get_by_id(customer_id)

    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    return customer


@customer_router.put("/{customer_id}", response_model=CustomerResponse)
def update_customer(
    customer_id: int, request: CustomerCreate, db: Session = Depends(get_db)
):
    repository = CustomerRepository(db)
    customer = repository.get_by_id(customer_id)

    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    customer.full_name = request.full_name
    customer.email = request.email
    customer.phone_number = request.phone_number

    return repository.update(customer)


@customer_router.delete("/{customer_id}")
def delete_customer(customer_id: int, db: Session = Depends(get_db)):
    repository = CustomerRepository(db)
    customer = repository.get_by_id(customer_id)

    if customer is None:
        raise HTTPException(status_code=404, detail="Customer not found")

    repository.delete(customer)

    return {"message": "Customer deleted successfully"}
