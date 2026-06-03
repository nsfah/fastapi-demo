from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app import schema, service
from app.utils.auth import require_basic_auth
from app.utils.database import get_db

router = APIRouter()


@router.get("/hello")
def hello_world():
    """Simple unauthenticated endpoint."""
    return {"message": "Hello World"}


@router.get("/secure-hello")
def secure_hello(username: str = Depends(require_basic_auth)):
    """Hello world protected by HTTP Basic auth."""
    return {"message": f"Hello World, {username}"}


# ---------------------------------------------------------------------------
# CRUD endpoints for the `constant` table (all protected by basic auth).
# ---------------------------------------------------------------------------


@router.get("/constants", response_model=list[schema.ConstantResponse])
def list_constants(
    db: Session = Depends(get_db),
    _: str = Depends(require_basic_auth),
):
    return service.get_constants(db)


@router.get("/constants/{constant_id}", response_model=schema.ConstantResponse)
def read_constant(
    constant_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_basic_auth),
):
    db_constant = service.get_constant(db, constant_id)
    if db_constant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Constant not found"
        )
    return db_constant


@router.post(
    "/constants",
    response_model=schema.ConstantResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_constant(
    constant: schema.ConstantUpsert,
    db: Session = Depends(get_db),
    _: str = Depends(require_basic_auth),
):
    return service.create_constant(db, constant)


@router.put("/constants/{constant_id}", response_model=schema.ConstantResponse)
def update_constant(
    constant_id: int,
    constant: schema.ConstantUpsert,
    db: Session = Depends(get_db),
    _: str = Depends(require_basic_auth),
):
    db_constant = service.get_constant(db, constant_id)
    if db_constant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Constant not found"
        )
    return service.update_constant(db, db_constant, constant)


@router.delete("/constants/{constant_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_constant(
    constant_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_basic_auth),
):
    db_constant = service.get_constant(db, constant_id)
    if db_constant is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Constant not found"
        )
    service.delete_constant(db, db_constant)
