from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/users")
def get_users():

    conn = psycopg2.connect(
        host="postgres",
        database="demo",
        user="admin",
        password="Password123"
    )

    cursor = conn.cursor()

    cursor.execute(
        "SELECT id,name FROM users"
    )

    rows = cursor.fetchall()

    result = []

    for row in rows:
        result.append({
            "id": row[0],
            "name": row[1]
        })

    cursor.close()
    conn.close()

    return result