
from sqlalchemy import Column, Integer, Float, String, Date

from app.database import Base


class ExpenseDB(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    amount = Column(Float, nullable=False)
    date = Column(Date, nullable=False)
    remark = Column(String, default="")
    category = Column(String, nullable=False)
    payment_mode = Column(String, nullable=False)
