import os
import time

import psycopg2
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Demo App")


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("DB_NAME", "appdb"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", "postgres"),
    )


@app.on_event("startup")
def init_db():
    # نحاول كذا مرة لحد ما الداتا بيز تجهز
    for _ in range(10):
        try:
            with get_conn() as conn, conn.cursor() as cur:
                cur.execute(
                    """CREATE TABLE IF NOT EXISTS notes (
                           id SERIAL PRIMARY KEY,
                           text TEXT NOT NULL
                       )"""
                )
            return
        except psycopg2.OperationalError:
            time.sleep(2)


class Note(BaseModel):
    text: str


@app.get("/")
def root():
    return {"message": "Demo app is running"}


@app.get("/health")
def health():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT 1")
    return {"status": "ok", "db": "connected"}


@app.post("/notes")
def add_note(note: Note):
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("INSERT INTO notes (text) VALUES (%s) RETURNING id", (note.text,))
        new_id = cur.fetchone()[0]
    return {"id": new_id, "text": note.text}


@app.get("/notes")
def list_notes():
    with get_conn() as conn, conn.cursor() as cur:
        cur.execute("SELECT id, text FROM notes ORDER BY id")
        rows = cur.fetchall()
    return [{"id": r[0], "text": r[1]} for r in rows]
