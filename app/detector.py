import cv2
import numpy as np
import easyocr
from PIL import Image

# Initialize EasyOCR Reader (English)
reader = easyocr.Reader(['en'], gpu=False)

def detect_protected_regions(image_np):
    """
    Detects the 'design pack image' to protect it.
    NOTE: In a production environment, this should be a trained YOLOv8 model 
    or Segment Anything Model (SAM) to find the specific graphic.
    For this demo, we use a placeholder logic (e.g., detecting a specific logo 
    via template matching or color thresholding).
    """
    # Mock: Returning an empty list. 
    # Replace with YOLO inference: model.predict(image_np)
    protected_masks = [] 
    return protected_masks

def extract_text_and_masks(image_np):
    """Runs OCR and returns text data and inpainting masks."""
    results = reader.readtext(image_np)
    
    text_data = []
    mask = np.zeros(image_np.shape[:2], dtype=np.uint8)
    protected_regions = detect_protected_regions(image_np)
    
    for (bbox, text, prob) in results:
        if prob < 0.3:
            continue
            
        # Convert bbox to integer coordinates
        (tl, tr, br, bl) = bbox
        tl = (int(tl[0]), int(tl[1]))
        br = (int(br[0]), int(br[1]))
        
        # Check overlap with protected regions (Logic placeholder)
        is_protected = False
        for pr in protected_regions:
            if check_overlap(tl, br, pr):
                is_protected = True
                break
                
        if not is_protected:
            text_data.append({
                "text": text,
                "bbox": [tl, br],
                "prob": prob
            })
            # Expand mask slightly for better inpainting
            cv2.rectangle(mask, (tl[0]-2, tl[1]-2), (br[0]+2, br[1]+2), 255, -1)
            
    return text_data, mask

def check_overlap(box1_tl, box1_br, box2):
    # Simple AABB collision detection placeholder
    return False