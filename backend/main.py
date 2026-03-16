from fastapi import FastAPI, UploadFile, File
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import shutil
import os

from backend.inference import reconstruct
from backend.config import UPLOAD_FOLDER, OUTPUT_FOLDER

app = FastAPI()

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")
app.mount("/output", StaticFiles(directory="output"), name="output")


@app.get("/")
def read_index():
    return FileResponse("frontend/index.html")


@app.post("/reconstruct")
async def reconstruct_image(file: UploadFile = File(...)):

    file_path = os.path.join(UPLOAD_FOLDER, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    result = reconstruct(file_path)

    return result