import logging
from modelos import Cliente, Servicio
from excepciones import ReservaInvalidaError, ServicioNoDisponibleError

class Reserva:
    def __init__(self, id_reserva: str, cliente: Cliente, servicio: Servicio, duracion: int):
        self.id_reserva = id_reserva
        self.cliente = cliente
        self.servicio = servicio
        self.duracion = duracion
        self.estado = "Pendiente"

    def procesar(self):
        print(f"\n Procesando {self.id_reserva}...")
        try:
            # Validación estricta de parámetros
            if not isinstance(self.duracion, int) or self.duracion <= 0:
                raise ReservaInvalidaError("La duración debe ser un número entero mayor a cero.")
            
            # Validación de disponibilidad
            if not self.servicio.validar_disponibilidad():
                # Encadenamiento de excepciones
                raise ServicioNoDisponibleError(f"El servicio '{self.servicio.nombre_servicio}' no tiene disponibilidad.") from None
            
            # Cálculo de costo
            costo = self.servicio.calcular_costo(self.duracion)

        except (ReservaInvalidaError, ServicioNoDisponibleError) as e:
            self.estado = "Fallida"
            logging.error(f"Error en {self.id_reserva}: {str(e)}")
            print(f" Error controlado: {e}")
            raise e  # Avisa al main que falló
            
        except Exception as e:
            self.estado = "Error Crítico"
            logging.critical(f"Inconsistencia grave en {self.id_reserva}: {str(e)}")
            print(f" Error inesperado en el cálculo de la operación.")
            raise e
            
        else:
            self.estado = "Confirmada"
            print(f"¡Éxito! Reserva aprobada para {self.cliente.nombre}. Costo: ${costo:.2f}")
            if hasattr(self.servicio, 'stock'):
                self.servicio.stock -= 1
                
        finally:
            print(f"Registro: {self.id_reserva} finalizó en estado [{self.estado}]")