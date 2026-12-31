from sqlalchemy import Boolean, Column, DateTime, Float, Integer
from sqlalchemy.sql import func

from app.db import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)

    # Features from the anonymized credit-card transaction dataset.
    Time = Column(Float, nullable=False)
    V1 = Column(Float, nullable=False)
    V2 = Column(Float, nullable=False)
    V3 = Column(Float, nullable=False)
    V4 = Column(Float, nullable=False)
    V5 = Column(Float, nullable=False)
    V6 = Column(Float, nullable=False)
    V7 = Column(Float, nullable=False)
    V8 = Column(Float, nullable=False)
    V9 = Column(Float, nullable=False)
    V10 = Column(Float, nullable=False)
    V11 = Column(Float, nullable=False)
    V12 = Column(Float, nullable=False)
    V13 = Column(Float, nullable=False)
    V14 = Column(Float, nullable=False)
    V15 = Column(Float, nullable=False)
    V16 = Column(Float, nullable=False)
    V17 = Column(Float, nullable=False)
    V18 = Column(Float, nullable=False)
    V19 = Column(Float, nullable=False)
    V20 = Column(Float, nullable=False)
    V21 = Column(Float, nullable=False)
    V22 = Column(Float, nullable=False)
    V23 = Column(Float, nullable=False)
    V24 = Column(Float, nullable=False)
    V25 = Column(Float, nullable=False)
    V26 = Column(Float, nullable=False)
    V27 = Column(Float, nullable=False)
    V28 = Column(Float, nullable=False)
    Amount = Column(Float, nullable=False)

    # Inference output.
    is_fraud = Column(Boolean, nullable=False)
    probability = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
