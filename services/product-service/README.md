# Product Service

FastAPI service that owns catalog entries and available stock.

## Run locally

1. Start a PostgreSQL database and set DATABASE_URL (see .env.example).
2. Install dependencies from requirements.txt.
3. Run: uvicorn app.main:app --reload --port 8000
4. Open /docs for the generated OpenAPI UI.

Endpoints: GET /health, GET /products, GET /products/{id}. Prices are integers in minor currency units (e.g. cents), avoiding floating point money values. Product creation and stock mutation are not exposed yet; seed/admin workflow is a team decision.
