# app/services/faq_service.py

from app.utils.clean_text import normalize
from app.services.payment_methods_service import get_payment_methods

def contains_any(text: str, keywords: list):
    return any(word in text for word in keywords)


FAQS = [

    # 🚚 Envíos
    {
        "keywords": ["envio", "envios", "entrega", "entregas", "tarda", "demora", "llega"],
        "response": "🚚 Los envíos tardan entre 2 y 5 días hábiles."
    },

    # 🕒 Horarios
    {
        "keywords": ["horario", "horarios", "atienden", "atiende", "hora", "abren", "cierran"],
        "response": "🕒 Atendemos de lunes a sábado de 9am a 6pm."
    },

    # 📦 Devoluciones
    {
        "keywords": ["devolucion", "devoluciones", "cambio", "cambios", "reembolso", "devolver"],
        "response": "📦 Puedes hacer cambios o devoluciones dentro de los primeros 7 días."
    },

    # 📱 WhatsApp / contacto
    {
        "keywords": ["whatsapp", "numero", "telefono", "contacto", "celular"],
        "response": "📱 Puedes contactarnos por WhatsApp: +57 300 123 4567"
    },

    # 🌐 Redes sociales
    {
        "keywords": ["instagram", "redes", "facebook", "tiktok"],
        "response": "🌐 Síguenos en Instagram: @mitienda"
    },

    # 🌎 Cobertura
    {
        "keywords": ["donde envian", "ciudades", "pais", "cobertura"],
        "response": "🌎 Hacemos envíos a todo el país."
    },

    # 📦 Procesamiento
    {
        "keywords": ["procesar", "preparar pedido", "cuando envian"],
        "response": "📦 Procesamos tu pedido en 24 horas antes del envío."
    },

    # ❌ Cancelaciones
    {
        "keywords": ["cancelar", "cancelacion", "cancelar pedido"],
        "response": "❌ Puedes cancelar tu pedido antes de que sea enviado."
    },

    # 💰 Reembolsos
    {
        "keywords": ["reembolso", "dinero", "devolver dinero"],
        "response": "💰 Los reembolsos se procesan en un plazo de 3 a 5 días hábiles."
    },

    # 📦 Seguimiento
    {
        "keywords": ["seguimiento", "rastrear", "tracking", "track"],
        "response": "📦 Puedes consultar el estado de tu pedido enviando tu número de pedido."
    },

    # 🚚 Costo de envío
    {
        "keywords": ["costo envio", "precio envio", "cuanto cuesta envio"],
        "response": "🚚 El costo de envío se calcula al finalizar la compra."
    },

    # 🎁 Promociones
    {
        "keywords": ["descuento", "promocion", "oferta", "cupon"],
        "response": "🎁 Tenemos promociones activas. ¿Te gustaría ver productos en oferta?"
    },

    # 📦 Stock
    {
        "keywords": ["disponible", "stock", "tienen", "hay"],
        "response": "📦 La disponibilidad depende del producto. ¿Cuál te interesa?"
    },

    # 👨‍💼 Asesor humano
    {
        "keywords": ["asesor", "persona", "humano", "hablar con alguien"],
        "response": "👨‍💼 Puedes hablar con un asesor por WhatsApp: +57 300 123 4567"
    },

    # 🛍️ Recomendación (venta)
    {
        "keywords": ["recomiendas", "mejor", "opcion"],
        "response": "😊 Puedo ayudarte a elegir el mejor producto. ¿Qué estás buscando?"
    }
]


def handle_faq(message: str):

    message = normalize(message)

    if contains_any(message, ["pago", "pagos", "metodo", "metodos", "tarjeta"]):
        methods = get_payment_methods()

        if methods:
            metodos = ", ".join(methods)
            return f"💳 Puedes pagar con: {metodos}"
        else:
            return "💳 Puedes pagar con tarjeta o transferencia."



    for faq in FAQS:
        if contains_any(message, faq["keywords"]):
            return faq["response"]

    return None