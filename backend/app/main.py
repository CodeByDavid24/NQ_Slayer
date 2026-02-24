from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from uuid import UUID

from .db import Base, engine, get_db
from .models import Trade
from .schemas import TradeCreate, TradeUpdate, TradeOut

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Trade Journal API")

# Local dev: Next.js runs on 3000
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/trades", response_model=TradeOut)
def create_trade(payload: TradeCreate, db: Session = Depends(get_db)):
    trade = Trade(**payload.model_dump())
    db.add(trade)
    db.commit()
    db.refresh(trade)
    return trade

@app.get("/trades", response_model=list[TradeOut])
def list_trades(db: Session = Depends(get_db)):
    return db.query(Trade).order_by(Trade.entry_time.desc()).all()

@app.get("/trades/{trade_id}", response_model=TradeOut)
def get_trade(trade_id: UUID, db: Session = Depends(get_db)):
    trade = db.query(Trade).filter(Trade.id == trade_id).first()
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")
    return trade

@app.put("/trades/{trade_id}", response_model=TradeOut)
def update_trade(trade_id: UUID, payload: TradeUpdate, db: Session = Depends(get_db)):
    trade = db.query(Trade).filter(Trade.id == trade_id).first()
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")

    updates = payload.model_dump(exclude_unset=True)
    for k, v in updates.items():
        setattr(trade, k, v)

    db.commit()
    db.refresh(trade)
    return trade

@app.delete("/trades/{trade_id}")
def delete_trade(trade_id: UUID, db: Session = Depends(get_db)):
    trade = db.query(Trade).filter(Trade.id == trade_id).first()
    if not trade:
        raise HTTPException(status_code=404, detail="Trade not found")
    db.delete(trade)
    db.commit()
    return {"deleted": True}