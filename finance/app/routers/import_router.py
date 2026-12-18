import csv
import io
from datetime import datetime
from fastapi import APIRouter, UploadFile, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Transaction, TransactionType

router = APIRouter()

# Default CSV column mappings for common German banks
# Users can extend this dict or pass custom mappings
DEFAULT_CSV_MAPPING = {
    "date": ["date", "datum", "umbuchungstag", "auftraggeber", "valuta"],
    "description": ["description", "verwendungszweck", "text", "empfaenger", "name"],
    "amount": ["amount", "betrag", "euro", "umsatz", "wertstellung"],
}


def parse_csv_content(content: str) -> list[dict]:
    """Parse CSV content and normalize column names."""
    reader = csv.DictReader(io.StringIO(content))
    rows = []

    for row in reader:
        normalized = {}
        for key, value in row.items():
            clean_key = key.strip().lower()
            normalized[clean_key] = value.strip() if value else ""
        rows.append(normalized)

    return rows


def find_column(row: dict, possible_names: list[str]) -> str:
    """Find the first matching column name from possible options."""
    for name in possible_names:
        if name in row:
            return name
    return None


@router.post("/csv")
async def import_csv(file: UploadFile, db: Session = Depends(get_db)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="File must be a CSV")

    content = await file.read()
    content_str = content.decode("utf-8-sig")  # Handle BOM

    rows = parse_csv_content(content_str)
    if not rows:
        raise HTTPException(status_code=400, detail="No data found in CSV")

    # Detect column names from first row
    first_row = rows[0]
    date_col = find_column(first_row, DEFAULT_CSV_MAPPING["date"])
    desc_col = find_column(first_row, DEFAULT_CSV_MAPPING["description"])
    amount_col = find_column(first_row, DEFAULT_CSV_MAPPING["amount"])

    if not all([date_col, desc_col, amount_col]):
        raise HTTPException(
            status_code=400,
            detail=f"Could not detect required columns. Found: {list(first_row.keys())}",
        )

    imported = 0
    errors = []

    for i, row in enumerate(rows, start=2):  # Start at 2 (header was row 1)
        try:
            date_str = row.get(date_col, "")
            desc = row.get(desc_col, "")
            amount_str = row.get(amount_col, "").replace(",", ".").replace("€", "").strip()

            # Parse date - try common German formats
            parsed_date = None
            for fmt in ["%d.%m.%Y", "%Y-%m-%d", "%d/%m/%Y", "%d.%m.%y"]:
                try:
                    parsed_date = datetime.strptime(date_str, fmt).date()
                    break
                except ValueError:
                    continue

            if not parsed_date:
                errors.append(f"Row {i}: Invalid date '{date_str}'")
                continue

            amount = float(amount_str)
            t_type = TransactionType.INCOME if amount > 0 else TransactionType.EXPENSE

            transaction = Transaction(
                date=parsed_date,
                description=desc,
                amount=abs(amount),
                type=t_type,
            )
            db.add(transaction)
            imported += 1

        except Exception as e:
            errors.append(f"Row {i}: {str(e)}")

    db.commit()

    return {
        "imported": imported,
        "errors": errors[:10],  # Limit error output
        "total_rows": len(rows),
    }