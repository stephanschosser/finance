# Financé

Persönliche Finanzübersicht und Haushaltsbuch, gebaut mit FastAPI.

## Features

- 📊 Dashboard mit Kontostand, Einnahmen und Ausgaben
- 💳 Transaktionen verwalten (hinzufügen, bearbeiten, löschen)
- 🏷️ Kategorien für Bewegungen zuordnen
- 📁 CSV-Import von Bankdaten (deutsche Bankformate unterstützt)
- 🌐 Web-Interface mit modernem UI

## Setup

```bash
# Virtual Environment erstellen
python -m venv venv
source venv/bin/activate  # Unter Windows: venv\Scripts\activate

# Abhängigkeiten installieren
pip install -r requirements.txt

# App starten
uvicorn app.main:app --reload
```

Die App läuft dann auf `http://localhost:8000`

## API-Dokumentation

Nach dem Start ist die interaktive API-Dokumentation verfügbar unter:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Projektstruktur

```
finance/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI App-Einstiegspunkt
│   ├── database.py          # SQLAlchemy Setup
│   ├── models.py            # Datenbankmodelle
│   ├── schemas.py           # Pydantic Schemas
│   ├── routers/
│   │   ├── __init__.py
│   │   ├── dashboard.py     # Dashboard-Route
│   │   ├── transactions.py  # Transaktionen CRUD
│   │   ├── categories.py    # Kategorien CRUD
│   │   └── import_router.py # CSV-Import
│   ├── templates/
│   │   └── dashboard.html
│   └── static/
│       ├── css/style.css
│       └── js/app.js
├── data/                    # SQLite-Datenbank (ignoriert)
├── requirements.txt
└── README.md
```

## Nächste Schritte

- [ ] Benutzer-Authentifizierung
- [ ] Kategorie-Verwaltung im UI
- [ ] Filter und Suche für Transaktionen
- [ ] Diagramme für Ausgabenanalyse
- [ ] Export als CSV/PDF
- [ ] Bank-API-Integration (z.B. GoCardless/FinTS)