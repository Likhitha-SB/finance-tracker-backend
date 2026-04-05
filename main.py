from fastapi import FastAPI, HTTPException
from database import engine, SessionLocal, Base
import models
from schemas import TransactionCreate

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Finance API is running"}


# ➕ CREATE (Admin only)
@app.post("/add-transaction")
def add_transaction(txn: TransactionCreate, role: str):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can add transactions")

    db = SessionLocal()

    new_txn = models.Transaction(
        amount=txn.amount,
        type=txn.type,
        category=txn.category,
        date=txn.date,
        notes=txn.notes
    )

    db.add(new_txn)
    db.commit()
    db.refresh(new_txn)
    db.close()

    return {"message": "Transaction added"}


# 📄 READ (All roles)
@app.get("/transactions")
def get_transactions(role: str):
    db = SessionLocal()
    data = db.query(models.Transaction).all()

    result = []
    for txn in data:
        result.append({
            "id": txn.id,
            "amount": txn.amount,
            "type": txn.type,
            "category": txn.category,
            "date": txn.date,
            "notes": txn.notes
        })

    db.close()
    return result


# ✏️ UPDATE (Admin only)
@app.put("/transaction/{id}")
def update_transaction(id: int, updated: TransactionCreate, role: str):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can update")

    db = SessionLocal()
    txn = db.query(models.Transaction).filter(models.Transaction.id == id).first()

    if not txn:
        db.close()
        raise HTTPException(status_code=404, detail="Transaction not found")

    txn.amount = updated.amount
    txn.type = updated.type
    txn.category = updated.category
    txn.date = updated.date
    txn.notes = updated.notes

    db.commit()
    db.close()

    return {"message": "Transaction updated"}


# ❌ DELETE (Admin only)
@app.delete("/transaction/{id}")
def delete_transaction(id: int, role: str):
    if role != "admin":
        raise HTTPException(status_code=403, detail="Only admin can delete")

    db = SessionLocal()
    txn = db.query(models.Transaction).filter(models.Transaction.id == id).first()

    if not txn:
        db.close()
        raise HTTPException(status_code=404, detail="Transaction not found")

    db.delete(txn)
    db.commit()
    db.close()

    return {"message": "Transaction deleted"}


# 📊 SUMMARY
@app.get("/summary")
def get_summary(role: str):
    db = SessionLocal()
    data = db.query(models.Transaction).all()

    total_income = 0
    total_expense = 0

    for txn in data:
        if txn.type == "income":
            total_income += txn.amount
        else:
            total_expense += txn.amount

    balance = total_income - total_expense

    db.close()

    return {
        "total_income": total_income,
        "total_expense": total_expense,
        "balance": balance
    }


# 🔍 FILTER (type, category, date)
@app.get("/transactions/filter")
def filter_transactions(role: str, type: str = None, category: str = None, date: str = None):
    db = SessionLocal()
    query = db.query(models.Transaction)

    if type:
        query = query.filter(models.Transaction.type == type)
    if category:
        query = query.filter(models.Transaction.category == category)
    if date:
        query = query.filter(models.Transaction.date == date)

    data = query.all()

    result = []
    for txn in data:
        result.append({
            "id": txn.id,
            "amount": txn.amount,
            "type": txn.type,
            "category": txn.category,
            "date": txn.date,
            "notes": txn.notes
        })

    db.close()
    return result


# 📊 CATEGORY SUMMARY (extra)
@app.get("/summary/category")
def category_summary(role: str):
    db = SessionLocal()
    data = db.query(models.Transaction).all()

    result = {}
    for txn in data:
        if txn.category not in result:
            result[txn.category] = 0
        result[txn.category] += txn.amount

    db.close()
    return result


# 🕒 RECENT TRANSACTIONS (extra)
@app.get("/summary/recent")
def recent_transactions(role: str):
    db = SessionLocal()
    data = db.query(models.Transaction).order_by(models.Transaction.id.desc()).limit(5).all()

    result = []
    for txn in data:
        result.append({
            "id": txn.id,
            "amount": txn.amount,
            "type": txn.type,
            "category": txn.category,
            "date": txn.date,
            "notes": txn.notes
        })

    db.close()
    return result 