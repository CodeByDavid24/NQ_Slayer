from datetime import datetime
from typing import Optional, Literal
from pydantic import BaseModel, Field
from uuid import UUID

Instrument = Literal["NQ", "MNQ"]
Direction = Literal["LONG", "SHORT"]

class TradeCreate(BaseModel):
    instrument: Instrument
    entry_time: datetime
    direction: Direction
    contracts: int = Field(ge=1)
    entry_price: float

    exit_time: Optional[datetime] = None
    exit_price: Optional[float] = None

    journal_htf: Optional[str] = None
    journal_pretrade: Optional[str] = None
    journal_execution: Optional[str] = None
    journal_emotions: Optional[str] = None
    journal_posttrade: Optional[str] = None
    journal_outcome_reason: Optional[str] = None

class TradeUpdate(BaseModel):
    instrument: Optional[Instrument] = None
    entry_time: Optional[datetime] = None
    direction: Optional[Direction] = None
    contracts: Optional[int] = Field(default=None, ge=1)
    entry_price: Optional[float] = None

    exit_time: Optional[datetime] = None
    exit_price: Optional[float] = None

    journal_htf: Optional[str] = None
    journal_pretrade: Optional[str] = None
    journal_execution: Optional[str] = None
    journal_emotions: Optional[str] = None
    journal_posttrade: Optional[str] = None
    journal_outcome_reason: Optional[str] = None

class TradeOut(BaseModel):
    id: UUID
    instrument: Instrument
    entry_time: datetime
    direction: Direction
    contracts: int
    entry_price: float

    exit_time: Optional[datetime]
    exit_price: Optional[float]

    journal_htf: Optional[str]
    journal_pretrade: Optional[str]
    journal_execution: Optional[str]
    journal_emotions: Optional[str]
    journal_posttrade: Optional[str]
    journal_outcome_reason: Optional[str]

    created_at: datetime

    class Config:
        from_attributes = True