from fastapi import FastAPI
from app.dal import get_all_data

app = FastAPI()

@app.get("/data")
def read_data():

    return get_all_data()
