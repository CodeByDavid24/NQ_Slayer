from sqlalchemy import Column, String, Integer, DateTime, Numeric, Text, func
from sqlalchemy.dialects.postgresql import UUID
import uuid
from .db import Base

class Trade(Base):
    __tablename__ = "trades"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    instrument = Column(String, nullable=False)   # "NQ" | "MNQ"
    entry_time = Column(DateTime(timezone=True), nullable=False)
    direction = Column(String, nullable=False)    # "LONG" | "SHORT"
    contracts = Column(Integer, nullable=False)
    entry_price = Column(Numeric, nullable=False)

    exit_time = Column(DateTime(timezone=True), nullable=True)
    exit_price = Column(Numeric, nullable=True)

    journal_htf = Column(Text, nullable=True)
    journal_pretrade = Column(Text, nullable=True)
    journal_execution = Column(Text, nullable=True)
    journal_emotions = Column(Text, nullable=True)
    journal_posttrade = Column(Text, nullable=True)
    journal_outcome_reason = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)