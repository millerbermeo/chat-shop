from app.services.ai_client import client
from app.services.classifier import classify_message
from app.services.faq_service import handle_faq

from app.prompts.soporte_prompt import soporte_prompt
from app.prompts.ventas_prompt import ventas_prompt
from app.prompts.general_prompt import general_prompt
from app.services.order_service import get_order_status


async def process_message(message: str, session: dict):

    try:

        if session.get("waiting_for_order_id"):

            if message.isdigit():
                session["waiting_for_order_id"] = False
                return get_order_status(message)
            else:
                return "Por favor enviame un número de pedido válido."
        
    
        faq_response = handle_faq(message)
        if faq_response:
            return faq_response

        # Dectectar intención del mensaje
        intent = await classify_message(message)

        if intent not in ["ventas", "soporte", "general"]:
            intent = "general"

        if intent == "soporte" and "pedido" in message.lower():
            session["waiting_for_order_id"] = True
            return "Claro, dime tu numero de pedido"

        if intent == "soporte":
            prompt = soporte_prompt(message)

        elif intent == "ventas":
            prompt = ventas_prompt(message)

        else:
            prompt = general_prompt(message)

        response = client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=200,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.content[0].text.strip()
    
    except Exception as e:
        return f"Ocurrio un error al procesar tu mensaje: {str(e)}"