from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse
import cv2
import numpy as np
import io
from PIL import Image
from app.detector import extract_text_and_masks
from app.renderer import inpaint_and_render

app = FastAPI(title="Tech Pack Translator API")

@app.post("/api/v1/translate")
async def translate_techpack(file: UploadFile = File(...)):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Invalid file type. Please upload an image.")
        
    # Read image
    contents = await file.read()
    nparr = np.fromstring(contents, np.uint8)
    image_np = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
    
    if image_np is None:
        raise HTTPException(status_code=400, detail="Could not decode image.")
        
    # Pipeline Execution
    text_data, mask = extract_text_and_masks(image_np)
    result_image = inpaint_and_render(image_np, text_data, mask)
    
    # Encode back to bytes
    _, buffer = cv2.imencode(".png", result_image)
    io_buf = io.BytesIO(buffer)
    
    return StreamingResponse(io_buf, media_type="image/png", headers={"Content-Disposition": "filename=translated_techpack.png"})

@app.get("/")
def health_check():
    return {"status": "Online", "message": "Tech Pack Translator API is running."}