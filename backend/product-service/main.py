from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/products")
def get_products():
    return [
        {"id": 101, "name": "Laptop"},
        {"id": 102, "name": "Keyboard"},
        {"id": 103, "name": "Mouse"}
    ]