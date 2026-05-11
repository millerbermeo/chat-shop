from app.services.ai_client import client
from app.utils.clean_text import normalize

async def classify_message(message: str):

    message = normalize(message)

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=5,
        messages=[
            {
                "role": "user",
                "content": f"""
Clasifica este mensaje en UNA palabra EXACTA:

ventas
soporte
general

Reglas:
- Responde SOLO una palabra
- No expliques

Mensaje: {message}
"""
            }
        ]
    )

    intent = response.content[0].text.strip().lower()

    if intent not in ["ventas", "soporte", "general"]:
        intent = "general"

    return intent