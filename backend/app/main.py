import os
from fastapi import FastAPI
import psycopg

app = FastAPI(title="PAC Three-Tier Backend")

@app.get("/health")
def health():
    return {"status": "UP", "service": "backend"}

@app.get("/db-check")
def db_check():
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        return {"database": "NOT_CONFIGURED"}
    with psycopg.connect(database_url) as connection:
        with connection.cursor() as cursor:
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
    return {"database": "UP", "result": result[0]}
