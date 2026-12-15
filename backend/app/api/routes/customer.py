from fastapi import APIRouter

customer_router = APIRouter(prefix="/customers", tags=["Customers"])

from fastapi import Depends, status
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.api.schemas.customer import CustomerCreate, CustomerResponse
from app.models.customer import Customer
from app.repositories.customer_repository import CustomerRepository


@customer_router.post(
    "/", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED
)
def create_customer(request: CustomerCreate, db: Session = Depends(get_db)):
    customer = Customer(**request.model_dump())

    repository = CustomerRepository(db)
    return repository.create(customer)
