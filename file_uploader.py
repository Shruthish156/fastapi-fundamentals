#file uploade : how to handle the file and text data from users 
from fastapi import FastAPI,UploadFile,Form,HTTPException,status
app=FastAPI(title="file_validation")
@app.post("/file_uploader")
async def file_uploader(file:UploadFile,name:str=Form()):
    content=await file.read(100)       #it read the file only 100
    return {
        "msg":"file uploaded successfully",
        "name":name,
        "size_bytes":len(content), #it give 100 because we read the only 100 we passed it 
        "file_name":file.filename,
        "file_content":file.content_type,  #like it is in pdf,jpg,or any other 
        "file_size":file.size          #it give size in byte form 
    }
""" 
if use len(content) and file.size both are gives same size in byte format but use in diffrent ways 
"""
    
#file validation
#appliaction file type validation
app=FastAPI(title="File_validation")
@app.post("/upload")
async def file_validation(file:UploadFile):
    content=await file.read()
    if file.content_type !="application/pdf" and  file.content_type!="image/jpeg":
        raise HTTPException(status_code=400,detail="file should be pdf and jpg format only")
    return{
        "msg":"file uploaded succesfully",
        "content_type":file.content_type
    }

#size validation
app=FastAPI()
@app.post("/size_valiadtion")
async def size_checker(file:UploadFile):
    content=await file.read()
    max_size=2*1024*1024  #(2MB)                          #1kb=1024 bytes  ,1MB=1*1024*1024 KB
    if len(content) >= max_size:
        raise HTTPException(status_code=404,detail="file should be two or lesser than 2 MB")
    return{
        "msg":"file uploaded successfully",
        "file_size":len(content)
    }
