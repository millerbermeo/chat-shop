
from app.services.api.config_service import get_cached_data

def get_payment_methods():
    data = get_cached_data("payments", "config")

    return data.get("metodos_pago", [])