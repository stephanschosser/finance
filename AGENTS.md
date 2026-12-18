# Financé Project - Repository Knowledge

## Project Overview
Financé is a personal finance web application built with FastAPI for tracking expenses and managing a household budget.

## Architecture
- **Framework**: FastAPI (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: Jinja2 templates + vanilla JavaScript
- **Structure**: 
  - `app/main.py` - Application entry point
  - `app/database.py` - Database setup and session management
  - `app/models.py` - SQLAlchemy models (Transaction, Category)
  - `app/schemas.py` - Pydantic request/response schemas
  - `app/routers/` - API route handlers (dashboard, transactions, categories, import)
  - `app/templates/` - HTML templates
  - `app/static/` - CSS and JavaScript files

## Key Features
1. **Dashboard** (`/`) - Shows balance, income, expenses, and recent transactions
2. **Transactions API** (`/api/transactions/`) - CRUD operations for transactions
3. **Categories API** (`/api/categories/`) - Manage expense/income categories
4. **CSV Import** (`/api/import/csv`) - Import bank transactions from CSV files

## Running the App
```bash
cd finance
python seed.py  # Optional: populate with sample data
uvicorn app.main:app --host 127.0.0.1 --port 8080
```

## Database
- SQLite database stored at `finance/data/finance.db`
- Auto-created on first run via SQLAlchemy metadata
- Two main tables: `transactions` and `categories`

## Important Patterns
- Transaction amounts: positive = income, negative = expense (stored as absolute value with type enum)
- Category relationships use foreign keys with optional assignment
- CSV import supports German date formats (DD.MM.YYYY, etc.)
- Template responses use new Starlette API: `TemplateResponse(request=request, name=..., context=...)`

## Testing
- Seed script available: `python seed.py`
- API docs available at `/docs` (Swagger) and `/redoc` (ReDoc)
