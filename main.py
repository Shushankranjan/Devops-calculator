from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "Calculator API",
        "endpoints": {
            "/health": "Check API health",
            "/add?a=1&b=2": "Add two numbers",
            "/sub?a=5&b=3": "Subtract two numbers",
            "/mul?a=4&b=3": "Multiply two numbers",
            "/div?a=10&b=2": "Divide two numbers"
        }
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}

@app.get("/sub")
def subtract(a: float, b: float):
    return {"result": a - b}

@app.get("/mul")
def multiply(a: float, b: float):
    return {"result": a * b}

@app.get("/div")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division by zero")
    return {"result": a / b}
