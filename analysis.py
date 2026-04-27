import pandas as pd
from schemas import ColumnStats

def analyze_csv(file_bytes: bytes, filename: str) -> dict:
    """Read CSV bytes and return full statistical analysis"""

    # Load CSV into Pandas DataFrame
    import io
    df = pd.read_csv(io.BytesIO(file_bytes))

    total_rows    = len(df)
    total_columns = len(df.columns)
    columns       = df.columns.tolist()

    # Missing values per column
    missing_values = df.isnull().sum().to_dict()
    missing_values = {k: int(v) for k, v in missing_values.items()}

    # Stats for each column
    numeric_stats = []
    for col in columns:
        dtype = str(df[col].dtype)
        null_count   = int(df[col].isnull().sum())
        unique_count = int(df[col].nunique())

        # Only calculate mean/median/min/max for numeric columns
        if df[col].dtype in ["int64", "float64"]:
            stats = ColumnStats(
                column_name  = col,
                data_type    = dtype,
                mean         = round(float(df[col].mean()), 2),
                median       = round(float(df[col].median()), 2),
                min          = round(float(df[col].min()), 2),
                max          = round(float(df[col].max()), 2),
                std_dev      = round(float(df[col].std()), 2),
                null_count   = null_count,
                unique_count = unique_count,
            )
        else:
            stats = ColumnStats(
                column_name  = col,
                data_type    = dtype,
                null_count   = null_count,
                unique_count = unique_count,
            )
        numeric_stats.append(stats)

    return {
        "filename"      : filename,
        "total_rows"    : total_rows,
        "total_columns" : total_columns,
        "columns"       : columns,
        "numeric_stats" : numeric_stats,
        "missing_values": missing_values,
        "message"       : f"Analysis complete for {filename}",
    }
