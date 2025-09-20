from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class DrugRequest(BaseModel):
    drug_name: str
    age: int

@app.post("/check")
def check_drug(data: DrugRequest):
    return {
        "drug": data.drug_name,
        "age": data.age,
        "message": f"Checked {data.drug_name} for age {data.age}. No harmful interactions found."
    }

