from fastapi import FastAPI, HTTPException
from datetime import date

app = FastAPI()

biodata = []


@app.post("/biodata")
def add_biodata(name: str, role: str, dob: date, number: int):

    for emp in biodata:
        if (
            emp["name"].lower() == name.lower()
            and emp["role"].lower() == role.lower()
            and emp["dob"] == dob
            and emp["number"] == number
        ):
            raise HTTPException(status_code=400, detail="Employee already exists")

    employee = {
        "name": name,
        "role": role,
        "dob": dob,
        "number": number
    }

    biodata.append(employee)

    return {"message": "Employee Added", "employee": employee}


@app.get("/biodata")
def get_biodata():
    return biodata