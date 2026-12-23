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
#patch (update)
@app.patch("/student/{name}")
def update_student(name:str,new_name:str,branch:str):
    for student in students:
        if student["name"]==name:                   #it check the name if it true then update it 
            student["name"]=new_name    
            return student                          #it return the sigle student deatils       
    return {
        "msg":"students not found"
    }
    
@app.patch("/student")
def update_student(name:str,new_name,branch:str):
    for student in students:
        if student["name"]==name:                   #it check the name if it true then update it 
            student["name"]=new_name    
            return students
            
    return {
        "msg":"students not found"
    }

#put (replace the data)
@app.put("/students/{name}/{branch}")
def replace_students(name:str,replace_name:str,replace_branch:str,branch:str):
    for student in students:
        if student["name"]==name:
            student["name"]=replace_name
            student["branch"]=replace_branch
            return {
                "msg":"replaced successfully",
                "name":replace_name,
                "branch":replace_branch
            }
    return {
        "msg":"not foundn"
    }

#delete (delete the existing code)
@app.delete("/students/{name}")
def delete_data(name:str,branch:str):
    for student in students:
        if student["name"]==name:
            students.remove(student)
            return {
                "msg":"we removed successfully",
                "student":student           
            }
    return {
        "msg":"name not matched"
    }



