from fastapi import FastAPI, UploadFile, File, HTTPException, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

import models, schemas, analysis
from database import engine, get_db

# ── Create MySQL tables automatically ────────────────────────────────────────
models.Base.metadata.create_all(bind=engine)

# ── App Setup ─────────────────────────────────────────────────────────────────
app = FastAPI(
    title="DataLens",
    description="CSV Statistical Insights Engine — Upload CSV and get instant analysis",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/", tags=["Health"])
def root():
    return {"message": "DataLens is running!", "docs": "/docs"}


@app.post("/analyze", response_model=schemas.AnalysisResponse, tags=["Analysis"])
async def analyze_csv(
    file: UploadFile = File(...),
    db  : Session    = Depends(get_db)
):
    """
    Upload a CSV file and get full statistical analysis:
    - Total rows & columns
    - Mean, Median, Min, Max, Std Dev for numeric columns
    - Missing value counts
    - Unique value counts
    """

    # Only allow CSV files
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="Only CSV files are allowed")

    # Read file bytes
    file_bytes = await file.read()
    if len(file_bytes) == 0:
        raise HTTPException(status_code=400, detail="Uploaded file is empty")

    # Run Pandas analysis
    result = analysis.analyze_csv(file_bytes, file.filename)

    # Save upload history to MySQL
    history = models.UploadHistory(
        filename   = file.filename,
        total_rows = result["total_rows"],
        total_cols = result["total_columns"],
        columns    = ", ".join(result["columns"]),
    )
    db.add(history)
    db.commit()

    return result


@app.get("/history", response_model=List[schemas.HistoryResponse], tags=["History"])
def get_upload_history(db: Session = Depends(get_db)):
    """Get list of all previously uploaded CSV files"""
    return db.query(models.UploadHistory).order_by(
        models.UploadHistory.uploaded_at.desc()
    ).all()


@app.delete("/history/{id}", tags=["History"])
def delete_history(id: int, db: Session = Depends(get_db)):
    """Delete a specific upload history record"""
    record = db.query(models.UploadHistory).filter(models.UploadHistory.id == id).first()
    if not record:
        raise HTTPException(status_code=404, detail=f"Record {id} not found")
    db.delete(record)
    db.commit()
    return {"message": f"Record {id} deleted successfully"}
