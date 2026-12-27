#file uploade : how to handle the file and text data from users 
from fastapi import FastAPI,UploadFile,Form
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
    
