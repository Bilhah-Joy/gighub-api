from fastapi import FastAPI

app = FastAPI(title="My Backend API")
@app.get("/")
def root():
    return{"message":"Hello from Joy Owino CIT Backend Course!"}
