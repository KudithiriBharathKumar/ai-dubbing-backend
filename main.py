from fastapi import FastAPI, File, UploadFile, Header, HTTPException
import shutil
import os

app = FastAPI()

API_KEY = "my-secret-key-123"

# create folders
os.makedirs("uploads", exist_ok=True)
os.makedirs("outputs", exist_ok=True)

# test API
@app.get("/")
def home():
    return {"message": "Server is running"}

# MAIN API (AWE_T4)
@app.post("/dub")
async def dub(
    file: UploadFile = File(...),
    targetLang: str = "en",
    x_api_key: str = Header(None)
):
    # API KEY CHECK
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid API Key")

    # save file
    file_path = f"uploads/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # simulate AI pipeline
    print("Audio Extraction...")
    print("Noise Reduction...")
    print("Diarization...")
    print("ASR...")
    print("Translation...")
    print("TTS...")
    print("Alignment...")

    # create output
    output_path = "outputs/dubbed_output.wav"
    with open(output_path, "w") as f:
        f.write("dummy dubbed audio")

    return {
        "message": "Dubbing completed successfully",
        "output_file": output_path
    }