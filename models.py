from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from sqlalchemy.sql import func
from database import Base

class UploadHistory(Base):
    __tablename__ = "upload_history"

    id          = Column(Integer, primary_key=True, index=True)
    filename    = Column(String(255), nullable=False)
    total_rows  = Column(Integer)
    total_cols  = Column(Integer)
    columns     = Column(Text)        # comma separated column names
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
