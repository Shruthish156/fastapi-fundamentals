#fast api methods/operation
#CRUD opeartion: 
#create : post (Add new data)
#read : get( read the data )
#update : post and patch (updata and replace the data)
#delete : delete(delete the existing data )

# create 
from fastapi import FastAPI               # import api
app=FastAPI(title="crud_operation")       #create the api application and give documentaion title name("crud_operation")
students=[
    {"name":"shruthisha",
    "branch":"AI-ML"},
    {
        "name":"ramu",
        "branch":"compueter science"
    }
]
@app.post("/students/{name}/{branch}")
def create_data(name:str,branch:str):
    for student in students:
        if student["name"]==name:
            return {"message":"already student existing!!!"}
    students.append({
        "name":name,
        "branch":branch
    })
    return {
        "massage":"succesfully add new students",
        "student-name":name,
        "branch":branch,
    }
""" 
 it show only newly added data bcz we use path paremeters like name and branch
"""

@app.post("/students")
def create_data(name:str,branch:str):
    for student in students:
        if student["name"]==name:
            return {"message":"already student existing!!!"}
    students.append({
        "name":name,
        "branch":branch
    })
    return students
"""
it show full old and newly added data bcz we not use path parameters in  end point   
"""

       
        


