import unicodedata
import re

def normalize(text: str) -> str:
    text = text.lower()
    text = unicodedata.normalize('NFD', text)
    text = ''.join(c for c in text if unicodedata.category(c) != 'Mn')

    # eliminar caracteres raros
    text = re.sub(r"[^a-z0-9\s]", "", text)

    # quitar espacios extra
    text = re.sub(r"\s+", " ", text).strip()

    return text