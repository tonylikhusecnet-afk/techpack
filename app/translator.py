from deep_translator import GoogleTranslator

# Garment industry glossary for context mapping
GLOSSARY = {
    "armhole": "夹圈",
    "placket": "门襟",
    "grading": "放码",
    "tech pack": "工艺单",
    "design pack": "设计包"
}

def translate_text(text: str) -> str:
    """Translates text to Chinese, applying domain-specific glossary."""
    # Check glossary first
    lower_text = text.lower().strip()
    if lower_text in GLOSSARY:
        return GLOSSARY[lower_text]
    
    try:
        # Using Google Translate API wrapper for demo. 
        # In production, use DeepL API or GPT-4 with system prompts.
        translated = GoogleTranslator(source='en', target='zh-CN').translate(text)
        return translated if translated else text
    except Exception as e:
        print(f"Translation error: {e}")
        return text