from sqlalchemy.orm import Session

from app import model, schema


def get_constants(db: Session) -> list[model.Constant]:
    return db.query(model.Constant).all()


def get_constant(db: Session, constant_id: int) -> model.Constant | None:
    return db.query(model.Constant).filter(model.Constant.id == constant_id).first()


def create_constant(db: Session, constant: schema.ConstantUpsert) -> model.Constant:
    db_constant = model.Constant(value=constant.value)
    db.add(db_constant)
    db.commit()
    db.refresh(db_constant)
    return db_constant


def update_constant(
    db: Session, db_constant: model.Constant, constant: schema.ConstantUpsert
) -> model.Constant:
    db_constant.value = constant.value
    db.commit()
    db.refresh(db_constant)
    return db_constant


def delete_constant(db: Session, db_constant: model.Constant) -> None:
    db.delete(db_constant)
    db.commit()
