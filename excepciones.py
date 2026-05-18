import logging

# Configuración automática del archivo de logs
logging.basicConfig(
    filename='errores.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    encoding='utf-8'
)

class SoftwareFJException(Exception):
    """Excepción base para todo el sistema."""
    pass

class ClienteInvalidoError(SoftwareFJException):
    """Para errores en la creación del cliente."""
    pass

class ServicioNoDisponibleError(SoftwareFJException):
    """Para cuando no hay stock o el recurso está ocupado."""
    pass

class ReservaInvalidaError(SoftwareFJException):
    """Para errores en los datos de la reserva."""
    pass