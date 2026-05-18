from abc import ABC, abstractmethod
from excepciones import ClienteInvalidoError

# 1. CLASE ABSTRACTA GENERAL
class EntidadSistema(ABC):
    def __init__(self, id_entidad: str):
        self._id_entidad = id_entidad  # Atributo protegido

    @abstractmethod
    def obtener_detalles(self) -> str:
        pass

# 2. CLASE CLIENTE (Encapsulación)
class Cliente(EntidadSistema):
    def __init__(self, id_cliente: str, nombre: str, email: str):
        super().__init__(id_cliente)
        # Validaciones estrictas requeridas
        if not nombre or not email:
            raise ClienteInvalidoError("El nombre y el email son obligatorios.")
        self.__nombre = nombre  # Atributo privado
        self.__email = email    # Atributo privado

    @property
    def nombre(self):
        return self.__nombre

    def obtener_detalles(self) -> str:
        return f"Cliente: {self.__nombre} (ID: {self._id_entidad})"

# 3. CLASE ABSTRACTA SERVICIO (Polimorfismo)
class Servicio(ABC):
    def __init__(self, id_servicio: str, nombre_servicio: str, costo_base: float):
        self.id_servicio = id_servicio
        self.nombre_servicio = nombre_servicio
        self.costo_base = costo_base

    @abstractmethod
    def calcular_costo(self, cantidad: int, *args, **kwargs) -> float:
        pass

    @abstractmethod
    def validar_disponibilidad(self) -> bool:
        pass

# 4. LAS 3 CLASES DERIVADAS
class ReservaSala(Servicio):
    def __init__(self, id_servicio: str, numero_sala: int, costo_base: float):
        super().__init__(id_servicio, f"Sala {numero_sala}", costo_base)
        self.ocupada = False

    def validar_disponibilidad(self) -> bool:
        return not self.ocupada

    def calcular_costo(self, horas: int, descuento: float = 0.0, catering: bool = False) -> float:
        if horas <= 0: raise ValueError("Las horas deben ser mayores a 0.")
        total = self.costo_base * horas
        if catering: total += 50000
        return total - (total * descuento)

class AlquilerEquipos(Servicio):
    def __init__(self, id_servicio: str, nombre_equipo: str, costo_base: float, stock: int):
        super().__init__(id_servicio, nombre_equipo, costo_base)
        self.stock = stock

    def validar_disponibilidad(self) -> bool:
        return self.stock > 0

    def calcular_costo(self, dias: int, seguro: bool = True) -> float:
        if dias <= 0: raise ValueError("Los días deben ser mayores a 0.")
        total = self.costo_base * dias
        if seguro: total *= 1.10
        return total

class AsesoriaEspecializada(Servicio):
    def __init__(self, id_servicio: str, consultor: str, costo_base: float):
        super().__init__(id_servicio, f"Asesoría con {consultor}", costo_base)

    def validar_disponibilidad(self) -> bool:
        return True  # Siempre disponible

    def calcular_costo(self, horas: int, urgente: bool = False) -> float:
        if horas <= 0: raise ValueError("Las horas deben ser mayores a 0.")
        total = self.costo_base * horas
        if urgente: total *= 1.30
        return total