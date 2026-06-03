from sqlalchemy import Column, Integer, String
from app.utils.database import Base


class Constant(Base):
    __tablename__ = "constant"

    id = Column(Integer, primary_key=True, index=True)
    value = Column(String, nullable=False)
