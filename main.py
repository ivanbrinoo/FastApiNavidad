from fastapi import FastAPI

app = FastAPI()
@app.get("/")
def metodoNavidad():
    return "Feliz Navidad"
