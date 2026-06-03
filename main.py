from fastapi import FastAPI
# core framework hn jo apko API banane me help krta hai
from pydantic import BaseModel
# data validation ke liye use hota hai, jisse apko apke data ko validate krne me help milti hai
from typing import List
# List type hinting ke liye use hota hai, jisse apko apke data ke type ko specify krne me help milti hai

app = FastAPI()

class Tea(BaseModel):
    id: int
    name: str
    price: float
    origin: str

teas: List[Tea] = []


@app.get("/")
def read_root():
    return {"message": "Welcome to the Tea House!"}

@app.get("/teas")
def get_teas():
    return teas


@app.post("/teas")
def add_tea(tea: Tea):
    teas.append(tea)
    return {"message": "Tea added successfully!", "tea": tea}

@app.put("/teas/{tea_id}")
def update_tea(tea_id: int, updated_tea: Tea):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            teas[index] = updated_tea
            return {"message": "Tea updated successfully!", "tea": updated_tea}
    return {"message": "Tea not found!"}


@app.delete("/teas/{tea_id}")
def delete_tea(tea_id: int):
    for index, tea in enumerate(teas):
        if tea.id == tea_id:
            deleted_tea = teas.pop(index)
            return {"message": "Tea deleted successfully!", "tea": deleted_tea}
    return {"message": "Tea not found!"}

@app.get("/teas/{tea_id}")
def get_tea(tea_id: int):
    for tea in teas:
        if tea.id == tea_id:
            return tea
    return {"message": "Tea not found!"}