#GET : get method for read the data and geeting/acquire the data
#POST : this method for add new data

#import the FastAPI class from fastapi package
from fastapi import FastAPI

#create the api application
app=FastAPI(title="API methods")
students=[
    {
        "Name":"shruthisha",
        "Branch":"AIML",
        "Company":"Amazon",
        "Package":1200000
    },
    {
        "Name":"Ramu",
        "Branch":"AIML",
        "Company":"Amazon",
        "Package":1100000
    }

]
#api application object
@app.post("/students")
def add_students(name:str,branch:str,company:str,package:int):
    for student in students:
        if student["Name"]==name:
            return {"message":"student name already exist do another student"}
    student={
        "Name":"shrutthish",
        "Branch":"AIML",
        "Company":"Amazon",
        "Package":1200000
    }
    students.append(student)
    return students