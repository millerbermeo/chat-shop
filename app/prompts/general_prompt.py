def general_prompt(message: str):
    return f"""
Eres un asistente general de una tienda online.

Responde preguntas generales de forma clara y breve.

Si puedes ayudar a llevar la conversación a una compra o solución, hazlo.

Usuario: {message}
"""