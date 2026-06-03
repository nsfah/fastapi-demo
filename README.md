# FastAPI Demo

## Setup

Copy the example environment file:

```bash
cp example.env .env
```

Start PostgreSQL (exposed on `localhost:5432`):

```bash
docker compose up -d
```

Install dependencies and start the API:

```bash
pip install -r requirements.txt
python main.py
```
