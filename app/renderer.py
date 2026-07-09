import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import os

# Load Chinese Font (Ensure you download NotoSansSC and put it in /fonts)
FONT_PATH = "/app/fonts/NotoSansSC-Regular.otf"

def inpaint_and_render(image_np, text_data, mask):
    """Removes original text and renders translated Chinese text."""
    # 1. Inpaint Background
    # cv2.INPAINT_TELEA works well for small text. For large blocks, use LaMa model.
    inpainted_img = cv2.inpaint(image_np, mask, inpaintRadius=3, flags=cv2.INPAINT_TELEA)
    
    # Convert to PIL for better font rendering (OpenCV doesn't support CJK natively)
    pil_img = Image.fromarray(cv2.cvtColor(inpainted_img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)
    
    try:
        font = ImageFont.truetype(FONT_PATH, size=20)
    except IOError:
        font = ImageFont.load_default()

    # 2. Render Translated Text
    for item in text_data:
        tl, br = item["bbox"]
        original_text = item["text"]
        
        # Translate
        from app.translator import translate_text
        zh_text = translate_text(original_text)
        
        # Calculate dynamic font size to fit bounding box
        box_width = br[0] - tl[0]
        box_height = br[1] - tl[1]
        font_size = max(10, min(box_height, 30))
        
        try:
            dynamic_font = ImageFont.truetype(FONT_PATH, size=font_size)
        except IOError:
            dynamic_font = font
            
        # Draw text (Adding a slight white background box if inpainting failed)
        draw.text((tl[0], tl[1]), zh_text, fill=(0, 0, 0), font=dynamic_font)
        
    # Convert back to OpenCV format
    result_np = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    return result_np