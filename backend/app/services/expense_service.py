
from sqlalchemy.orm import Session

from app.models.db_expense import ExpenseDB


def serialize_expense(expense):
    if expense is None:
        return None

    return {
        "id": expense.id,
        "amount": float(expense.amount),
        "date": expense.date.isoformat(),
        "remark": expense.remark or "",
        "category": expense.category,
        "payment_mode": expense.payment_mode
    }


def get_all_expenses(db: Session):
    expenses = (
        db.query(ExpenseDB)
        .order_by(ExpenseDB.id.desc())
        .all()
    )
    return [serialize_expense(expense) for expense in expenses]


def get_expense_by_id(db: Session, expense_id: int):
    expense = (
        db.query(ExpenseDB)
        .filter(ExpenseDB.id == expense_id)
        .first()
    )
    return serialize_expense(expense)


def add_expense(db: Session, expense):
    db_expense = ExpenseDB(
        amount=expense.amount,
        date=expense.date,
        remark=expense.remark,
        category=expense.category,
        payment_mode=expense.payment_mode
    )

    db.add(db_expense)
    db.commit()
    db.refresh(db_expense)

    return serialize_expense(db_expense)


def update_expense(db: Session, expense_id: int, expense):
    db_expense = (
        db.query(ExpenseDB)
        .filter(ExpenseDB.id == expense_id)
        .first()
    )

    if db_expense is None:
        return None

    db_expense.amount = expense.amount
    db_expense.date = expense.date
    db_expense.remark = expense.remark
    db_expense.category = expense.category
    db_expense.payment_mode = expense.payment_mode

    db.commit()
    db.refresh(db_expense)

    return serialize_expense(db_expense)


def delete_expense(db: Session, expense_id: int):
    db_expense = (
        db.query(ExpenseDB)
        .filter(ExpenseDB.id == expense_id)
        .first()
    )

    if db_expense is None:
        return None

    deleted_expense = serialize_expense(db_expense)

    db.delete(db_expense)
    db.commit()

    return deleted_expense
