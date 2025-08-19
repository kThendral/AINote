from fastapi import FastAPI,UploadFile, File

app = FastAPI()

@app.post("/transcribe")
async def transcribe(file: UploadFile= File(...)) -> dict:
    return {"filename": file.filename, "transcript": "(stub) hello world"}