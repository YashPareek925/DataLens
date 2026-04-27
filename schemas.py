from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime

class ColumnStats(BaseModel):
    column_name : str
    data_type   : str
    mean        : Optional[float] = None
    median      : Optional[float] = None
    min         : Optional[float] = None
    max         : Optional[float] = None
    std_dev     : Optional[float] = None
    null_count  : int
    unique_count: int

class AnalysisResponse(BaseModel):
    filename      : str
    total_rows    : int
    total_columns : int
    columns       : List[str]
    numeric_stats : List[ColumnStats]
    missing_values: Dict[str, int]
    message       : str

class HistoryResponse(BaseModel):
    id          : int
    filename    : str
    total_rows  : int
    total_cols  : int
    columns     : str
    uploaded_at : datetime

    class Config:
        from_attributes = True
