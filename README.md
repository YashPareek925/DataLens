# 📊 DataLens — CSV Statistical Insights Engine

A REST API built with **FastAPI**, **Pandas**, and **MySQL** that accepts CSV file uploads and returns detailed statistical analysis instantly.

---

## 🚀 Tech Stack

| Tool | Purpose |
|------|---------|
| FastAPI | Web framework & routing |
| Pandas | CSV reading & statistical analysis |
| SQLAlchemy | ORM for MySQL |
| PyMySQL | MySQL database driver |
| python-multipart | File upload handling |

---

## 📁 Project Structure

```
DataLens/
├── main.py          # All routes (analyze, history)
├── analysis.py      # Pandas analysis logic
├── database.py      # MySQL connection
├── models.py        # UploadHistory table
├── schemas.py       # Request/response validation
├── requirements.txt
├── .env.example
└── .gitignore
```

---

## ⚙️ Setup & Installation

```bash
# 1. Clone repo
git clone https://github.com/yourusername/DataLens.git
cd DataLens

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate       # Windows
source venv/bin/activate    # Linux/Mac

# 3. Install dependencies
pip install -r requirements.txt

# 4. Create MySQL database
# In MySQL: CREATE DATABASE datalensdb;

# 5. Setup environment variables
cp .env.example .env
# Edit .env with your MySQL credentials

# 6. Run server
uvicorn main:app --reload
```

Open docs at: **http://127.0.0.1:8000/docs**

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/analyze` | Upload CSV → get full analysis |
| GET | `/history` | View all uploaded files history |
| DELETE | `/history/{id}` | Delete a history record |

---

## 📦 Sample Response

```json
{
  "filename": "sales.csv",
  "total_rows": 500,
  "total_columns": 5,
  "columns": ["id", "name", "price", "quantity", "date"],
  "numeric_stats": [
    {
      "column_name": "price",
      "data_type": "float64",
      "mean": 149.99,
      "median": 120.0,
      "min": 10.0,
      "max": 999.0,
      "std_dev": 85.4,
      "null_count": 0,
      "unique_count": 230
    }
  ],
  "missing_values": {"id": 0, "name": 2, "price": 0},
  "message": "Analysis complete for sales.csv"
}
```

---

## 👨‍💻 Author

**Yash Pareek** | BCA Student — Maharshi Dayanand University Ajmer  
[GitHub](https://github.com/YashPareek925/) • [LinkedIn](www.linkedin.com/in/yash-pareek-475765341)
