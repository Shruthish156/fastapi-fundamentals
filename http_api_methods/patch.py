#patch : it is for update ot=r modify the existing data
from fastapi import FastAPI
app=FastAPI(title="API methods")
students=[
    {
        "name":"shruthisha",
        "branch":"aiml"

    }
]
@app.patch("/patch")
def update_student(name:str,branch:str):
    for student in students:
        if student["name"]==name:
            student["company"]="Google"
            return student
    return {"message":"records not found"}